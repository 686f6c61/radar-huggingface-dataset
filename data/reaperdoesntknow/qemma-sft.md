# reaperdoesntknow/Qemma-sft

## Resumen

Qemma-sft es un modelo de lenguaje experimental creado por el usuario reaperdoesntknow (Convergent Intelligence LLC: Research Division) que fusiona a nivel de pesos dos modelos preentrenados: el backbone de Gemma-3 (1B) y la atencion de Qwen3 (0.6B). El resultado es un modelo hibrido de aproximadamente 1B de parametros con atencion de estilo Qwen reagrupada a la configuracion de cabezas de Gemma (4 x 256), entrenado posteriormente mediante SFT para seguir instrucciones y razonamiento paso a paso. Se distribuye bajo licencia OSL-3.0 y esta pensado exclusivamente para investigacion.

El modelo parte de `google/gemma-3-1b-it` y `Qwen/Qwen3-0.6B`, y su interes reside en la propuesta metodologica del autor (el marco "Discrepancy Calculus") mas que en un rendimiento competitivo: se trata de una prueba de concepto sobre fusion de arquitecturas y ajuste fino ligero. El entrenamiento completo suma alrededor de 1.152 pasos repartidos entre warm-start, pretraining adicional y SFT sobre tres datasets publicos.

Es relevante ahora como ejemplo de tecnicas de model merging y SFT de bajo coste en modelos pequenos, pero no debe confundirse con un modelo listo para produccion: no hay benchmarks publicados, el autor reconoce riesgo de alucinacion y la model card tiene inconsistencias (por ejemplo, el repo ocupa 28,1 GB pese a ser un modelo de ~1B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: backbone Gemma-3 (26 capas, hidden 1152, MLP 6912) con atencion de estilo Qwen3 reagrupada a 4 x 256 cabezas |
| Parametros totales | no disponible (aproximadamente 1B, derivado de Gemma-3 1B + Qwen3 0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | en (ingles) |
| Licencia | osl-3.0 |
| Formato de pesos | safetensors (libreria transformers; repo de 28,1 GB) |

## Arquitectura y entrenamiento

Qemma-sft es un transformer denso que combina el cuerpo y la MLP de Gemma-3 (26 capas, dimension oculta 1152, MLP de 6912) con un mecanismo de atencion de estilo Qwen3 proyectado y alineado a la dimension oculta de Gemma. Las cabezas de atencion se reagrupan en la configuracion 4 x 256 de Gemma. Utiliza el tokenizador y la plantilla de chat de Gemma-3 (`chat_template.jinja`). La fusion se realiza a nivel de pesos, sin adaptadores.

El entrenamiento es un SFT escalonado: aproximadamente 512 pasos de warm-start con datos estilo Alpaca, 256 pasos de pretraining adicional sobre O1-OPEN/OpenO1-SFT, 128 pasos de SFT con Jackrong/gpt-oss-120b-reasoning-STEM-5K y 256 pasos de SFT con O1-OPEN/OpenO1-SFT. Se uso TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu y Datasets 4.4.1. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa; el enfasis esta en el razonamiento paso a paso inducido por los datos de SFT. El autor enmarca el trabajo en su marco teorico "Discrepancy Calculus", sin validacion externa conocida.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat de Gemma-3.
- Seguimiento de instrucciones y razonamiento paso a paso (objetivo declarado del SFT).
- Asistencia basica en codigo y analisis, segun el uso previsto declarado por el autor.
- Punto de partida para SFT o RLHF adicionales (uso previsto explicito).
- Soporte de tool calling y function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en model merging: servir como banco de pruebas para estudiar la fusion de atencion de Qwen3 con el cuerpo de Gemma-3 y medir el impacto en perplejidad y seguimiento de instrucciones.
- Experimentos de SFT de bajo coste: el modelo puede reentrenarse en CPU o GPU modesta para validar recetas de datos (Alpaca, OpenO1, STEM) antes de escalar a modelos mayores.
- Generacion de texto en ingles para prototipos: respuestas conversacionales simples en entornos de desarrollo donde no se requiere calidad de produccion.
- Razonamiento paso a paso en dominios STEM sencillos: el SFT con gpt-oss-120b-reasoning-STEM-5K busca inducir cadenas de razonamiento utiles para problemas matematicos y cientificos basicos.
- Docencia y divulgacion: ilustrar como se combinan tokenizadores, cabezas de atencion y dimensiones ocultas en la practica con codigo de transformers.
- Base para destilacion: al ser pequeno (~1B), puede actuar como estudiante en pipelines de destilacion desde modelos mayores, siguiendo la linea de otros modelos del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 2-2,5 GB para pesos de ~1B de parametros, mas overhead de activaciones y cache KV (no confirmado por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; tambien en CPU para inferencia lenta.
- Opciones de despliegue: transformers (soporte nativo, pipeline text-generation); text-generation-inference aparece en los tags; no se ofrecen pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion manual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qemma-sft | ~1B (hibrido Gemma-3 + Qwen3) | no disponible | OSL-3.0 | Hugging Face, transformers |
| google/gemma-3-1b-it | ~1B | no disponible en esta ficha | Gemma license | Hugging Face, amplio ecosistema |
| Qwen/Qwen3-0.6B | ~0,6B | no disponible en esta ficha | Apache 2.0 (segun modelo base) | Hugging Face, amplio ecosistema |

Comparativa de rendimiento: no disponible (Qemma-sft no publica benchmarks frente a sus modelos base). En cuanto a soporte de ecosistema, los modelos base cuentan con cuantizaciones GGUF, integracion en Ollama y validacion comunitaria, mientras que Qemma-sft solo ofrece pesos en transformers.

## Limitaciones y advertencias

- Riesgo de alucinacion reconocido explicitamente por el autor.
- No apto para decisiones criticas de seguridad, medicas, legales o financieras.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Licencia OSL-3.0: impone obligaciones de copyleft sobre obras derivadas; revisar compatibilidad antes de uso comercial.
- Inconsistencia entre el tamano del repo (28,1 GB) y un modelo de ~1B, lo que sugiere artefactos de entrenamiento o pesos duplicados; conviene inspeccionar los ficheros antes de descargar.
- Sin benchmarks publicados ni validacion independiente; el marco teorico del autor no cuenta con respaldo externo conocido.
- Model card con erratas ("licence", "Additional" con mayuscula, fechas de actualizacion posteriores a la creacion) que reducen la fiabilidad de la documentacion.
- No se documentan longitudes de contexto, cuantizaciones ni soporte de tool calling, lo que limita su uso en pipelines de agentes.
- Modelo experimental de un unico autor; sin garantias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-sft
- Modelo base Gemma-3 1B: https://huggingface.co/google/gemma-3-1b-it
- Modelo base Qwen3 0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset O1-OPEN/OpenO1-SFT: https://huggingface.co/datasets/O1-OPEN/OpenO1-SFT
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset Jackrong/gpt-oss-120b-reasoning-STEM-5K: https://huggingface.co/datasets/Jackrong/gpt-oss-120b-reasoning-STEM-5K
- Paper Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Paper Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Paper Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Repositorio TRL: https://github.com/huggingface/trl
