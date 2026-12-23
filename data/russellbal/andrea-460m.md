# russellbal/ANDREA-460M

## Resumen

ANDREA-460M es un modelo de lenguaje decoder-only de 467,3 millones de parámetros desarrollado por el autor russellbal dentro del proyecto permacomputer, una iniciativa de modelos abiertos entrenados en GPUs de consumo. El modelo se entrenó íntegramente en una única RTX 4090 durante 1.160.192 pasos, empleando un currículo controlado por bandits (UCB1) sobre datos abiertos en inglés.

Su relevancia radica en que implementa una arquitectura propia, deliberadamente distinta de GPT-2 y LLaMA, con decisiones de diseño poco habituales como RMSNorm sin ganancia aprendible, QK-Norm por cabeza, RoPE y un tokenizador basado en segmentación por variedad sucesora de Harris (1955). El checkpoint publicado es bit-idéntico al checkpoint de entrenamiento en CUDA, verificado tensor a tensor.

Con 8.192 tokens de contexto, licencia AGPL-3.0 y pesos en safetensors, está orientado a investigación y experimentación más que a producción. Su formato de prompt es estricto y fuera de distribución si no se respeta la plantilla de chat.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer con RMSNorm sin ganancia, RoPE (base 10000), QK-Norm por cabeza, SwiGLU, sin sesgos, LM head sin atar |
| Parámetros totales | 467.284.480 (metadatos Hub: 456.798.720) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | No disponible (pesos publicados en float32) |
| Idiomas soportados | Inglés (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |
| Dimensión de embedding | 1.280 |
| Cabezas de atención | 20 (GQA 20Q:4KV según la tabla de linaje) |
| Capas | 20 |
| Vocabulario | 24.837 (256 bytes + 24.576 segmentos + 4 tokens de turno + BOS) |
| Tokenizador | Harris successor-variety, 24.576 segmentos de morfemas |
| Pasos de entrenamiento | 1.160.192 |
| Precisión | float32 |
| Tamaño del repo | 18,4 GB |

## Arquitectura y entrenamiento

ANDREA-460M no sigue el diseño de GPT-2 ni de LLaMA. Emplea RMSNorm sin ganancia aprendible en varias posiciones: sobre la suma de embeddings antes de la capa 0, por cabeza en q y k tras la proyección (QK-Norm), y una RMSNorm final sin ganancia sobre el flujo residual antes del LM head. La atención usa RoPE con base 10000 sobre q y k con pares (2i, 2i+1), sin tabla posicional. El MLP es SwiGLU con anchura oculta 4096 (`down(silu(gate(x)) * up(x))`). Todas las proyecciones carecen de sesgos y el LM head no está atado a la matriz de embeddings. La fórmula de RMSNorm es `x * (mean(x^2) + 1e-05) ** -0.5`.

El entrenamiento se realizó sobre el dataset ANDREA (fuentes megachat-v8: chat, diálogo, prosa, texto de referencia y lógica) mediante un currículo por fases con bandit UCB1 que repondera las fuentes según la pérdida por fuente del modelo. Los datos se filtraron para eliminar texto sucio, contenido no inglés y rechazos del asistente. No se menciona RLHF ni DPO. El tokenizador usa segmentación por variedad sucesora de Harris (1955), sin reglas específicas de idioma, con fallback a bytes para secuencias no vistas. El formato de diálogo en el corpus es de una sola línea con `> pregunta / < respuesta` y turnos unidos por ` / `; la plantilla de chat del repo reproduce exactamente ese formato.

## Capacidades

- Generación de texto en inglés con formato conversacional (`> pregunta / < respuesta`).
- Razonamiento básico y texto de referencia o lógica, según la composición del corpus de entrenamiento.
- Soporte de tokens de turno para herramienta y resultado (`<|turn_tool|>`, `<|turn_result|>`), lo que permite estructurar llamadas a herramientas en el formato del tokenizador.
- Capacidad multilingüe limitada al inglés; el corpus se filtró para eliminar contenido no inglés.
- Decodificación por muestreo recomendada (temperature 0.7); la decodificación greedy degenera en repetición a esta escala.
- No dispone de modo de razonamiento explícito, visión, audio ni ajuste de alineación.

## Casos de uso

- Investigación de arquitecturas: el modelo sirve como banco de pruebas para estudiar decisiones de diseño poco comunes (RMSNorm sin ganancia, QK-Norm, tokenizador Harris) en un tamaño manejable de 467M parámetros y con implementación de referencia incluida en el repo.
- Experimentos de tokenización: al usar segmentación por variedad sucesora con fallback a bytes, es útil para evaluar cómo se comporta un vocabulario morfológico sin reglas lingüísticas frente a BPE en tareas de round-trip de bytes.
- Estudio de currículos con bandits: el entrenamiento con UCB1 por fuente permite reproducir y analizar cómo la reponderación dinámica afecta la pérdida por dominio.
- Generación de diálogo sintético en inglés: con la plantilla de chat correcta y temperature 0.7, puede producir pares pregunta-respuesta coherentes para aumentar datasets de conversación.
- Evaluación de formatos de prompt: útil para medir la sensibilidad de un modelo pequeño a la distribución del prompt (el autor documenta que un prompt en prosa sin plantilla produce salida incoherente).
- Pruebas de despliegue en GPU de consumo: al caber en una RTX 4090 y publicarse en float32, permite validar pipelines de inferencia con `trust_remote_code` y comparar precisión frente a cuantizaciones.
- Análisis de interpretabilidad: el repo cita 15 sondas de interpretabilidad (ANDREA-PROBES) que pueden reproducirse sobre estos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, aproximadamente 1,9 GB solo para pesos (467M × 4 bytes), más overhead de activaciones y KV cache para 8.192 tokens de contexto; el repo ocupa 18,4 GB por incluir múltiples artefactos.
- GPU recomendadas: RTX 4090 (fue la GPU de entrenamiento), A100, H100; cualquier GPU con al menos 4-6 GB de VRAM debería poder ejecutar inferencia en float32.
- Cabe en GPU de consumo: sí, en RTX 4090 y en GPUs consumer con 6 GB o más; en cuantizaciones de 8 o 4 bits cabría en GPUs de gama media, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers con `trust_remote_code=True` (implementación de referencia en los tres archivos `*_andrea.py` del repo). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; al ser una arquitectura propia, la integración en esos motores requeriría portar la implementación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ANDREA-460M | 467,3M | 8.192 | AGPL-3.0 | Hugging Face, safetensors, `trust_remote_code` | Arquitectura propia, tokenizador Harris, entrenado en RTX 4090 |
| GPT-2 medium | 355M | 1.024 | MIT | Hugging Face, transformers | Arquitectura estándar, ampliamente soportada |
| SmolLM-360M | 360M | 2.048 | Apache-2.0 | Hugging Face, transformers, llama.cpp | Entrenado con datos curados, soporte amplio de motores |
| Qwen2.5-0.5B | 494M | 32.768 | Apache-2.0 | Hugging Face, transformers, vLLM, llama.cpp | Multilingüe, contexto largo, ecosistema maduro |

La comparativa se basa en datos públicos de los modelos alternativos; no se dispone de benchmarks del modelo ANDREA para comparar rendimiento numérico.

## Limitaciones y advertencias

- Sesgos conocidos: entrenado solo con datos en inglés filtrados; no se documentan análisis de sesgo.
- Riesgo de alucinación: el autor lo reconoce explícitamente; el modelo absorbe material factual pero inventa y no tiene ajuste de alineación.
- Limitaciones de contexto e idioma: contexto de 8.192 tokens y solo inglés; el corpus se filtró para eliminar contenido no inglés.
- Restricciones de licencia: AGPL-3.0, licencia copyleft que impone obligaciones de distribución de código fuente en servicios en red; revisar antes de uso comercial.
- Formato de prompt crítico: fuera de la plantilla de chat (`> pregunta / < respuesta`) la salida degenera en incoherencia; usar `add_special_tokens=False` degrada la generación porque elimina el BOS.
- Decodificación: la decodificación greedy degenera en repetición; se recomienda muestreo con temperature 0.7.
- Sin filtrado de seguridad: no hay alineación ni filtrado más allá de la limpieza del corpus; no debe usarse para consejo, moderación ni decisiones que afecten a personas.
- Dependencia de código remoto: requiere `trust_remote_code=True` y los archivos `*_andrea.py` del repo, lo que implica ejecutar código del autor.
- Ecosistema limitado: al ser arquitectura propia, no hay soporte documentado en motores de inferencia estándar como vLLM o llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/russellbal/ANDREA-460M
- Hub de la familia ANDREA: https://huggingface.co/russellbal/ANDREA
- Modelo hermano ANDREA-120M: https://huggingface.co/russellbal/ANDREA-120M
- Repositorio de código y procedencia: https://git.unturf.com
- Papers citados: ANDREA-WHITEPAPER (entrenamiento) y ANDREA-PROBES (15 sondas de interpretabilidad), referenciados en la model card sin URL directa disponible.
