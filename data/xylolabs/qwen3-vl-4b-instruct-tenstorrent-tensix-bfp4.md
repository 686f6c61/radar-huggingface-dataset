# Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4 es una cuantización del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, adaptada por Xylolabs para su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo original es un transformer denso de tipo vision-language que procesa entradas de imagen y texto y genera texto, con unas capacidades destacadas en percepción visual, OCR multilingüe, razonamiento espacial y comprensión de vídeo de larga duración.

La aportación de esta variante no es un nuevo entrenamiento, sino un proceso de cuantización post-entrenamiento (GPTQ sobre formatos de bloque bfloat4 y bfloat8) orientado al hardware Tensix de Tenstorrent. Con 4.437.815.808 parámetros totales, el paquete cuantizado ocupa 3,294 GB empaquetado, frente a los aproximadamente 8,9 GB del repositorio completo, lo que facilita su despliegue en entornos con memoria limitada o en NPUs específicas.

Es relevante ahora porque permite ejecutar un modelo visión-lenguaje de 4B en hardware alternativo a las GPU convencionales, con una degradación de calidad medida (KL medio de 0,0284 respecto a BF16) y con licencia Apache 2.0, lo que abre la puerta a usos comerciales en pipelines de inferencia sobre Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso vision-language (Qwen3-VL), con Interleaved-MRoPE para asignación frecuencial temporal |
| Parametros totales | 4.437.815.808 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K nativo, expandible a 1M (según model card del modelo base) |
| Tipos de cuantizacion | BFP4 (MLP en bfloat4_b), bfloat8_b en atención, resto en bf16; también disponible en BF16 de referencia |
| Idiomas soportados | en, ko (según metadatos del repo); el modelo base declara OCR en 32 idiomas y capacidades multilingües amplias |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), con scripts `pack_tensix.py` y `verify_grid.py` para empaquetado en Tensix |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer denso multimodal que combina un codificador visual con un decodificador de lenguaje, unificando la comprensión de texto e imagen. Incorpora Interleaved-MRoPE, una variante de codificación posicional rotatoria que asigna frecuencias completas a lo largo del tiempo, lo que mejora la comprensión de secuencias de vídeo largas y el razonamiento espacial. El contexto nativo es de 256K tokens, ampliable a 1M, y el modelo soporta grounding 2D y 3D, OCR en 32 idiomas y reconocimiento visual amplio.

Sobre el entrenamiento del modelo base no se detallan en la información disponible el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO; la model card del autor solo reproduce la descripción upstream sin cifras de entrenamiento. La innovación técnica de esta variante concreta es la cuantización GPTQ con formatos de bloque bfloat4/bfloat8 para Tensix, con una métrica de fidelidad explícita: KL medio de 0,0284 frente a BF16 (mejorado desde 0,0423 en una revisión anterior), manteniendo el tamaño empaquetado en 3,294 GB. Los scripts de empaquetado y verificación provienen de tensix-bfp-gptq v0.1.0, también bajo Apache 2.0.

## Capacidades

- Generación de texto y razonamiento multimodal: responde preguntas sobre imágenes y combina información visual y textual.
- Comprensión de imagen: descripción, reconocimiento de objetos, escenas, productos, personajes, flora y fauna.
- OCR multilingüe: soporte de 32 idiomas, robusto ante baja iluminación, desenfoque, inclinación y caracteres poco frecuentes o antiguos.
- Comprensión de vídeo: manejo de vídeos de horas de duración con indexación a nivel de segundo y recuperación completa.
- Percepción espacial avanzada: posiciones de objetos, puntos de vista, oclusiones, grounding 2D y 3D para razonamiento espacial y agentes encarnados.
- Agente visual: operación de interfaces gráficas de PC y móvil, reconocimiento de elementos, invocación de herramientas y ejecución de tareas.
- Codificación visual: generación de Draw.io, HTML, CSS y JavaScript a partir de imágenes o vídeos.
- Razonamiento STEM y matemático con análisis causal y respuestas basadas en evidencia.
- Soporte de tool calling y function calling integrado en el modelo base.
- Capacidades multilingües amplias, aunque los metadatos del repo solo declaran en y ko.

## Casos de uso

- Automatización de atención al cliente con imágenes: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas de pantalla o fotos de productos, gracias a su ventana de contexto de 256K tokens y a su OCR multilingüe.
- Extracción de datos de documentos escaneados: digitalización de facturas, formularios y documentos históricos con OCR robusto en 32 idiomas, adecuado para pipelines de ingesta documental.
- Agente de automatización de interfaces: operación de GUIs de PC o móvil reconociendo elementos y ejecutando acciones, útil para pruebas automatizadas de software o asistentes de accesibilidad.
- Generación de código a partir de maquetas: conversión de capturas de interfaces en HTML/CSS/JS o diagramas Draw.io, integrándose en flujos de prototipado rápido.
- Análisis de vídeo de vigilancia o industrial: indexación y consulta de vídeos de horas de duración con recuperación a nivel de segundo, para detección de eventos o auditoría.
- Razonamiento espacial para robótica o agentes encarnados: grounding 2D/3D para localizar objetos y planificar interacciones en entornos físicos simulados.
- Despliegue en entornos con NPU Tenstorrent: inferencia de un modelo visión-lenguaje de 4B en Wormhole o Blackhole con 3,294 GB de pesos, útil cuando no se dispone de GPU dedicada.

## Benchmarks y rendimiento

La información disponible solo incluye la métrica de fidelidad de la cuantización respecto a BF16, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| KL medio a BF16 (BFP4, revisión 2026-11-27) | 0,0284 |
| KL medio a BF16 (revisión anterior) | 0,0423 |
| Tamano empaquetado | 3,294 GB |
| Tamano del repo completo | 8,9 GB |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos cuantizados empaquetados ocupan 3,294 GB; en BF16 el modelo base ronda los 8,9 GB. La VRAM real dependerá del runtime y del contexto utilizado.
- GPU recomendadas: el modelo está pensado para NPUs Tenstorrent Tensix (Wormhole, Blackhole); para ejecución en GPU convencional se puede usar el modelo base o cargar los pesos con `device_map="auto"` en transformers, aunque el formato BFP4 está optimizado para Tensix.
- Cabe en GPU de consumo: el modelo base de 4B en BF16 puede caber en GPUs de 12-16 GB; la variante cuantizada de 3,294 GB es aún más ligera, aunque su formato está orientado a Tensix.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), scripts `pack_tensix.py` y `verify_grid.py` para Tensix; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4 | 4.437.815.808 | 256K (hasta 1M) | Apache 2.0 | Hugging Face, formato Tensix |
| Qwen3-VL-4B-Instruct (base) | 4.437.815.808 | 256K (hasta 1M) | Apache 2.0 | Hugging Face, BF16 |
| Otros modelos vision-language de ~4B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una degradación medible (KL medio de 0,0284 frente a BF16); para tareas sensibles a precisión conviene validar contra el modelo base.
- El formato está optimizado para NPUs Tenstorrent Tensix; su uso en GPU convencional puede no aprovechar las ventajas de la cuantización.
- Los metadatos del repo declaran solo inglés y coreano, aunque el modelo base tiene capacidades multilingües más amplias; no se garantiza el rendimiento en otros idiomas.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en descripciones visuales detalladas o en OCR de documentos degradados.
- Sesgos conocidos del modelo base no detallados en la información disponible; se recomienda auditar en el dominio de aplicación.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y los avisos del archivo NOTICE.
- El modelo es de tipo Instruct, no Thinking; no se incluye modo de razonamiento extendido en esta variante.
- No se documentan latencias ni throughput en producción, por lo que el rendimiento real debe medirse en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- README upstream: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/blob/ebb281ec70b05090aa6165b016eac8ec08e71b17/README.md
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Chat Qwen: https://chat.qwenlm.ai/
- Benchmarks del autor: BENCHMARKS.md en el repositorio del modelo
- Papers citados en metadatos: arXiv:2505.09388, arXiv:2502.13923, arXiv:2409.12191, arXiv:2308.12966
