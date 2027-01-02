# plasmova/Superintelligence-2

## Resumen
Superintelligence-2 es un modelo de lenguaje de 151,6 millones de parámetros publicado por el usuario plasmova bajo licencia Apache 2.0 y orientado a generación de texto y razonamiento en inglés. Se presenta como la segunda versión de una familia denominada Superintelligence, entrenada supuestamente con 50.000 millones de tokens y una ventana de contexto de 4.000 tokens, según declara el autor en la model card.

El modelo se publica en formato safetensors con código personalizado (`custom_code`) y dependencia de la librería transformers. Su relevancia práctica es limitada: los resultados declarados en GSM8K (27,07 %), MATH-500 (6,60 %), ARC-Challenge (27,39 %), HellaSwag (36,43 %) y PIQA (62,08 %) están muy por debajo de modelos de tamaño similar bien establecidos, y ninguna métrica aparece verificada de forma independiente.

A pesar del nombre y de la etiqueta de "razonamiento", el perfil de rendimiento corresponde a un modelo pequeño con capacidad de sentido común y matemáticas básicas muy contenida. Debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo decoder-only (inferida de la librería `transformers` y la tarea `text-generation`; el autor no detalla la arquitectura) |
| Parametros totales | 151.593.344 (aproximadamente 151,6 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.000 tokens (según la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; requiere `custom_code` en `transformers` |

## Arquitectura y entrenamiento
La model card indica que se trata de un modelo de 151,6 M de parámetros entrenado con 50.000 millones de tokens y una ventana de contexto de 4.000 tokens. No se especifica el número de capas, dimensión del modelo, número de cabezas de atención ni detalles del tokenizador. Tampoco se describe la composición del dataset de entrenamiento ni si se emplearon técnicas de ajuste como RLHF, DPO o SFT.

El checkpoint publicado corresponde a `checkpoints/grpo/best.pt`, en el paso 200, lo que sugiere que se aplicó aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) sobre el modelo base. No hay información pública sobre la naturaleza o el volumen de los datos de recompensa utilizados en esa fase, ni sobre otros procesos de alineamiento. No se documentan innovaciones técnicas como decodificación especulativa, atención lineal o mecanismos híbridos SSM/transformer.

## Capacidades
- Generación de texto en inglés en modo conversacional, según el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Razonamiento matemático básico: resuelve problemas aritméticos sencillos con precisión moderada en GSM8K (27,07 %) y muy limitada en MATH-500 (6,60 %).
- Conocimiento científico elemental: 81,90 % en SciQ, uno de los pocos resultados relativamente alto del modelo.
- Razonamiento de sentido común y comprensión lectora limitada: 36,43 % en HellaSwag, 53,35 % en WinoGrande y 62,08 % en PIQA.
- No hay evidencia publicada de soporte de tool calling, function calling, uso como agente ni razonamiento multi-paso.
- No se documenta capacidad multimodal (visión, audio), modo de pensamiento explícito ni etiquetas think.
- El modelo está orientado solo a texto y filtrado en inglés; no se declara soporte multilingüe.

## Casos de uso
- Prototipado de pipelines de generación de texto en investigación: el modelo es pequeño (151,6 M) y cabe en una CPU o GPU de gama baja, lo que permite iterar sobre prompts y flujos de evaluación sin grandes recursos. Es adecuado solo como base de pruebas, no como componente final de producto.
- Experimentación académica sobre alineamiento con GRPO: dado que el checkpoint publicado proviene de una fase GRPO, puede servir como caso de estudio reproducible de cómo aplicar RL a modelos pequeños, con la advertencia de que los resultados son modestos.
- Preguntas de cultura científica de nivel introductorio: el rendimiento en SciQ (81,90 %) hace que el modelo pueda usarse en demos de respuesta a preguntas cerradas sobre conceptos científicos básicos, siempre con corrección humana.
- Generación de texto corto en inglés con contexto reducido: para completar frases, resumir párrafos breves o redactar textos narrativos sencillos en inglés, dentro de la ventana de 4.000 tokens.
- Evaluación comparativa de modelos pequeños: las métricas declaradas permiten usar Superintelligence-2 como punto de referencia en estudios sobre modelos de menos de 200 M de parámetros, aunque las cifras no están verificadas de forma independiente.
- Base para fine-tuning posterior: la licencia Apache 2.0 facilita ajustes sobre el modelo en dominios específicos en inglés, siempre que el usuario asuma que el punto de partida rinde por debajo de alternativas como Qwen2.5-0.5B o SmolLM2-135M en tareas de razonamiento.

## Benchmarks y rendimiento
Los resultados proceden del `model-index` declarado por el autor. Ninguna métrica está verificada de forma independiente (`verified: false`). El checkpoint publicado es `checkpoints/grpo/best.pt`, paso 200.

| Benchmark | Superintelligence-2 (151,6 M) | Superintelligence-1 (72,9 M) | Delta |
|---|---|---|---|
| GSM8K (`pass@1`, 0-shot, 1.319 filas) | 27,07 % (357/1319) | 18,95 % | +8,12 pp |
| MATH-500 (`pass@1`, 0-shot, 500 filas) | 6,60 % (33/500) | 4,00 % | +2,60 pp |
| ARC-Challenge (`acc_norm`, 0-shot) | 27,39 % (acc: 23,98 %) | 27,30 % | +0,09 pp |
| ARC-Easy (`acc`, 0-shot) | 52,82 % | no disponible | no disponible |
| SciQ (`acc`, 0-shot) | 81,90 % | no disponible | no disponible |
| WinoGrande (`acc`, 0-shot, validación) | 53,35 % | no disponible | no disponible |
| HellaSwag (`acc_norm`, 0-shot, validación) | 36,43 % | no disponible | no disponible |
| PIQA (`acc_norm` / `acc`, 0-shot, validación) | 62,08 % / 61,59 % | no disponible | no disponible |

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,3 GB solo para pesos (151,6 M × 2 bytes), más overhead de memoria de activaciones y caché KV para 4.000 tokens, que llevan el total por debajo de 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna puede ejecutar el modelo. No se requiere A100, H100 ni similares. Una RTX 3060, RTX 4090, Apple Silicon M1 o incluso una CPU de escritorio son suficientes para inferencia.
- Cabe con holgura en GPU de gama baja y en equipos sin GPU dedicada, lo que facilita prototipado local.
- Opciones de despliegue: al usar `transformers` con `custom_code`, el despliegue estándar es la propia librería `transformers`. No hay pesos GGUF publicados, por lo que llama.cpp y Ollama no son opciones directas sin conversión previa. vLLM y TGI podrían no soportar `custom_code` sin adaptaciones; no se documenta compatibilidad.
- Latencia y throughput estimados: no disponible. Para un modelo de 151,6 M, una GPU consumer ofrece decenas o cientos de tokens por segundo, pero el dato concreto no está publicado.
- Tamaño del repositorio en el Hub: 0,6 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Superintelligence-2 | 151,6 M | 4.000 tokens | 27,07 % (declarado) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Superintelligence-1 | 72,9 M | no disponible | 18,95 % (declarado) | no disponible | Hugging Face |
| Alternativas de menos de 200 M (Qwen2.5-0.5B, SmolLM2-135M) | entre 135 M y 500 M | 32.000 tokens o más en el caso de Qwen2.5-0.5B | rendimientos superiores en los benchmarks habituales | Apache 2.0 en la mayoría | Ampliamente disponibles y validadas por la comunidad |

No hay datos publicados de comparación directa entre Superintelligence-2 y modelos de tamaño similar; los valores de la columna de alternativas son referencias generales no incluidas en la información proporcionada y deberían confirmarse en las fichas oficiales de cada modelo.

## Limitaciones y advertencias
- Riesgo alto de alucinación: el modelo es pequeño (151,6 M) y su rendimiento en HellaSwag (36,43 %) y ARC-Challenge (27,39 %) indica comprensión limitada del contexto y del conocimiento del mundo.
- Rendimiento matemático débil: 27,07 % en GSM8K y 6,60 % en MATH-500 implican que no es fiable para tareas aritméticas o razonamiento multi-paso sin verificación humana.
- Idiomas: solo se declara inglés. No hay soporte documentado para castellano ni otros idiomas.
- Contexto corto: 4.000 tokens limita el uso en aplicaciones conversacionales de varios turnos o documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, redistribución y modificación, siempre que se mantenga el aviso de licencia y la atribución correspondiente. El código personalizado (`custom_code`) asociado debe revisarse por si impone condiciones adicionales.
- Validación: ninguna métrica está verificada de forma independiente, el modelo tiene 0 descargas y 0 likes en el Hub, y el nombre comercial ("Superintelligence-2") no está respaldado por resultados que estén al nivel de los modelos de referencia del sector.
- Dependencia de `custom_code`: la carga del modelo requiere `trust_remote_code=True` en `transformers`, lo que implica ejecutar código del autor y aumenta el riesgo en entornos sensibles.
- Producción: no se recomienda en aplicaciones donde la corrección de respuestas sea crítica (asesoramiento médico, legal, financiero) sin validación humana y sin una comparación previa con alternativas de tamaño y madurez similares.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/plasmova/Superintelligence-2
- Repositorio GitHub del proyecto (enlace presente en la model card): https://github.com/CyberTofue/Superintelligence-2
- Recursos gráficos de la model card (no son documentación técnica): https://raw.githubusercontent.com/CyberTofue/Superintelligence-2/master/assets/logo.svg y https://raw.githubusercontent.com/CyberTofue/Superintelligence-2/master/assets/logo-light.svg
- No se han encontrado papers, blogs, demos ni discusiones adicionales en la información disponible.
