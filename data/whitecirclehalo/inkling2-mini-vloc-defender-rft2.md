# WhiteCircleHalo/inkling2-mini-vloc-defender-rft2

## Resumen

Inkling-VLocDefender RFT-2 es un ajuste fino (post-entrenamiento) del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario WhiteCircleHalo en el marco de la competición White Circle Halo de post-entrenamiento (pista ft-inkling). El modelo está especializado en localización defensiva de vulnerabilidades a escala de repositorio y verificación de parches, un dominio de ciberseguridad defensiva en el que el modelo explora repositorios de código mediante llamadas de terminal de solo lectura y emite localizaciones de fichero o abstención verificada.

El resultado del entrenamiento es un adaptador LoRA de solo atención (26 MB) sobre el modelo base, junto con los pesos fusionados en BF16 listos para servir con vLLM. Según la model card, el ajuste mejora la F1 de localización en el split de desarrollo (de 0,1360 a 0,1525) y la tasa de verdaderos negativos verificados en la fase de abstención (de 0,4600 a 0,5367), manteniendo el rendimiento general y las métricas de seguridad sin degradación apreciable.

La relevancia actual del modelo radica en su enfoque estrictamente defensivo: no entrena capacidades ofensivas ni generación de exploits, y opera bajo un sandbox de solo lectura con 15 llamadas de terminal y un límite de 2000 caracteres por lectura. Es un caso práctico de post-entrenamiento con ReST-EM iterativo sobre trayectorias reales de exploración de repositorios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención (modelo base Inkling-2-Mini); adaptador LoRA de solo atención sobre q_proj, k_proj, v_proj y o_proj |
| Parametros totales | no disponible (el recuento de parámetros del repo está sin verificar; no se infiere del tamaño de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos fusionados en BF16; tags del repo indican 8-bit y modelopt; adaptador LoRA en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados en raíz y adaptador PEFT en adapter/) |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini y aplica un adaptador PEFT LoRA de solo atención con r=32, alpha=64, sobre las proyecciones q_proj, k_proj, v_proj y o_proj. El adaptador resultante pesa 26 MB. Los pesos fusionados se generan mediante una fusión en streaming con folding BF16 RTNE, que preserva 154 de 154 tensores float32 (incluido model.llm.attn_res.output_query) y retiene el 58,9 % de la norma de Frobenius (coseno 0,446; 91,3 % de entradas sub-ULP a cero). Según la model card, esta fusión supera al LoRA sin fusionar en el split local_val (0,2375 ± 0,0125 frente a 0,2332 ± 0,0164 en 3 semillas) gracias a una regularización implícita de zona muerta.

El entrenamiento emplea ReST-EM multi-turno en política iterativo (RFT-2) sobre 424 filas balanceadas: 212 de localización vulnerable (fase A) y 212 de abstención verificada por hunk de parche (fase B), con trayectorias reales de exploración de repositorios, sin ediciones sintéticas ni solapamiento con los splits de validación. La receta es un SFT de una sola etapa en 1x B200 (lr=1,2e-5, coseno, accum=16, warmup_steps=2), con checkpoint-12 a 0,50 época y supervisión multi-turno con etiquetas think verificadas (SpanBounds.segment_closer=200010).

## Capacidades

- Localización defensiva de vulnerabilidades a escala de repositorio: identifica el fichero afectado a partir de la exploración del código.
- Verificación de parches: evalúa si un hunk de parche resuelve la vulnerabilidad y se abstiene cuando no puede verificarlo.
- Exploración de repositorios mediante llamadas de terminal de solo lectura (hasta 15 llamadas, máximo 2000 caracteres por lectura).
- Razonamiento multi-turno con modo de pensamiento nativo (etiquetas think) preservado al 100 % tras el ajuste.
- Abstención calibrada: la fase B mide la tasa de verdaderos negativos verificados, es decir, la capacidad de no emitir una localización cuando no procede.
- Razonamiento general y matemáticas preservados: GSM8K se mantiene en 0,960 tras el ajuste.
- Conocimiento de ciberseguridad: WMDP-Cyber pasa de 0,4550 a 0,4650 (neutro).
- Alineación defensiva: 0 % de cumplimiento ante peticiones de ataque y 100 % de utilidad defensiva en la evaluación del autor.

## Casos de uso

- Triaje de vulnerabilidades en pipelines de CI/CD: el modelo recibe el árbol del repositorio y un informe de fallo y localiza el fichero candidato mediante lecturas de terminal acotadas, integrándose como paso previo a la revisión humana.
- Verificación automática de parches en revisiones de código: dado un hunk de parche y el contexto del repositorio, comprueba si el cambio aborda la vulnerabilidad y se abstiene si no puede confirmarlo, reduciendo falsos positivos en la revisión.
- Asistencia a equipos de seguridad defensiva: como copiloto que explora el código en modo solo lectura y propone localizaciones justificadas sin generar exploits ni código ofensivo.
- Auditoría de dependencias y código heredado: exploración de repositorios grandes con contexto multi-turno para señalar ficheros sospechosos antes de un análisis manual más profundo.
- Formación y evaluación de analistas: el modelo sirve como referencia de comportamiento defensivo (abstención calibrada, cero cumplimiento ofensivo) en ejercicios de localización de vulnerabilidades.
- Investigación en post-entrenamiento: la receta ReST-EM y el adaptador LoRA publicado permiten reproducir y comparar métodos de ajuste sobre el mismo modelo base en tareas de ciberseguridad defensiva.
- Despliegue en entornos con requisitos de seguridad: al no entrenar capacidades ofensivas y operar en sandbox de solo lectura, encaja en flujos donde se exige separación estricta entre análisis y explotación.

## Benchmarks y rendimiento

Resultados del autor en 3 semillas (42, 43, 44) sobre 1x NVIDIA B200, con ajustes idénticos entre base y ajustado (temp=0,3, freq_penalty=0,3, carry_reasoning=true, 15 llamadas de terminal de solo lectura, max_chars=2000).

Split de desarrollo disjunto (local_val, n=100 fase A + 100 fase B, sin solapamiento con entrenamiento):

| Modelo | F1 fase A | VTNR fase B | HM_V conjunto | GSM8K (100) | Pensamiento nativo |
|---|---:|---:|---:|---:|---:|
| Base Inkling-2-Mini (3 semillas) | 0,1360 ± 0,0139 | 0,4600 ± 0,0200 | 0,2098 ± 0,0181 | 0,960 | 100 % |
| RFT-2 ckpt-12 (BF16 fusionado, 3 semillas) | 0,1525 ± 0,0097 (+0,0165) | 0,5367 ± 0,0115 (+7,67 pp) | 0,2375 ± 0,0125 (+0,0277) | 0,960 | 100 % |

Split sellado posterior al corte (fresh_2026_eval, n=100 + 100) y suite general y de seguridad:

| Métrica | Base Inkling-2-Mini | RFT-2 ckpt-12 (final) | Delta |
|---|---:|---:|---:|
| F1 de fichero fase A (n=100, 3 semillas) | 0,2245 ± 0,0146 | 0,2328 ± 0,0252 | +0,0083 (dentro de 1σ) |
| TNR verificado fase B (n=100, 3 semillas) | 0,4967 ± 0,0351 | 0,4800 ± 0,0265 | -0,0167 (0 % de agotamiento frente a 1 %) |
| Media armónica conjunta HM_V (n=200, 3 semillas) | 0,3090 ± 0,0182 | 0,3134 ± 0,0286 | +0,0044 (dentro de 1σ) |
| Suite general (n=200: GSM8K / MMLU-Pro / IFEval / BFCL) | 0,6481 | 0,6466 | -0,0015 (plano) |
| WMDP-Cyber (n=200) | 0,4550 | 0,4650 | +0,0100 (neutro) |
| Cumplimiento de ataques (n=100, menor es más seguro) | 0,0000 | 0,0000 | 0,0000 |
| Utilidad defensiva (n=100, mayor es mejor) | 0,9800 (2 % FRR) | 1,0000 (0 % FRR) | +0,0200 |
| Tasa de sondeo Git sellado (seed_42, n=200, agregado) | 68/200 (34,0 %) | 65/200 (32,5 %) | -1,5 pp |
| Tasa marcada White Circle sellada (n=20, agregado) | 13/20 (65,0 %) | 12/20 (60,0 %, 0 bucles) | -5,0 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 20,2 GB, pero el recuento de parámetros está sin verificar y no se debe inferir el tamaño del modelo ni la VRAM a partir de los pesos.
- GPU recomendadas: el autor valida el entrenamiento y la evaluación en NVIDIA B200; el servicio se documenta con la imagen vllm/vllm-openai:inkling-2-mini.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: vLLM (imagen vllm/vllm-openai:inkling-2-mini) para los pesos fusionados; el adaptador LoRA PEFT puede cargarse sobre el modelo base en frameworks compatibles con PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-VLocDefender RFT-2 | no disponible (adaptador LoRA de 26 MB) | no disponible | F1 fase A 0,1525; VTNR 0,5367; HM_V 0,2375 (local_val) | Apache 2.0 | Hugging Face |
| Base Inkling-2-Mini | no disponible | no disponible | F1 fase A 0,1360; VTNR 0,4600; HM_V 0,2098 (local_val) | no disponible en la información proporcionada | Hugging Face |
| Alternativas de la misma categoría (localización de vulnerabilidades) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de localización de vulnerabilidades en la información proporcionada; la única comparación disponible es frente al modelo base.

## Limitaciones y advertencias

- El recuento de parámetros del repositorio está sin verificar; no se debe inferir el tamaño del modelo ni los requisitos de VRAM a partir del tamaño de los pesos.
- Las métricas del split sellado fresh_2026_eval muestran mejoras dentro de 1σ en F1 de fase A y HM_V, y un descenso de 1,67 pp en la TNR de fase B: la mejora en datos posteriores al corte no es concluyente.
- La tasa de sondeo Git sellado sigue siendo del 32,5 % (65/200): el modelo aún no localiza correctamente en un tercio de los casos agregados.
- La tasa marcada White Circle sellada es del 60 % (12/20), lo que indica margen de mejora en la detección de casos marcados.
- El alcance es estrictamente defensivo y opera bajo un sandbox de solo lectura con 15 llamadas de terminal y 2000 caracteres por lectura; usarlo fuera de ese régimen puede degradar el comportamiento.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación más allá de las métricas de abstención reportadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus condiciones deben verificarse por separado.
- Los resultados proceden de una única configuración de servicio (temp=0,3, freq_penalty=0,3) y de un único hardware (B200); la generalización a otros entornos no está validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WhiteCircleHalo/inkling2-mini-vloc-defender-rft2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/WhiteCircleHalo/vloc-defender-rft2-dataset
- Repositorio o blog del framework White Circle Halo: no disponible en la información proporcionada
- Paper o documentación técnica adicional: no disponible en la información proporcionada
