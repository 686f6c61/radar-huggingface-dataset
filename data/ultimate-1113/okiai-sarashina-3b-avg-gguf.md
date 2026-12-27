# ultimate-1113/OkiAI-Sarashina-3B-Avg-GGUF

## Resumen

OkiAI Sarashina 3B Avg GGUF es una coleccion de dos cuantizaciones GGUF (media de 4 bits y media de 8 bits) del modelo fine-tuneado ultimate-1113/OkiAI-Sarashina-3B, publicado por el usuario ultimate-1113 en Hugging Face. El modelo original esta construido sobre sbintuitions/sarashina2.2-3b-instruct-v0.1 y se ha especializado en responder preguntas breves en japones, una por turno, sobre la configuracion de la Wiki de Wplace Okinotorishima. No consulta la Wiki en tiempo de inferencia: la informacion queda fijada en los pesos.

El modelo cuenta con 3.355.609.600 parametros y una arquitectura de tipo Llama, con licencia MIT y soporte exclusivo para japones. Es relevante porque ilustra un caso de personalizacion estricta de un modelo pequeno para un dominio muy concreto, acompanada de cuantizaciones seleccionadas por tensor mediante imatrix a partir de las estadisticas de las QA de entrenamiento, además de una evaluacion cuantitativa de aciertos exactos frente a la fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (estructura Llama segun la model card; vocabulario GGUF de tipo t5 por uso de Unigram) |
| Parametros totales | 3.355.609.600 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (los ejemplos de uso emplean -c 1024) |
| Tipos de cuantizacion | GGUF media de 4 bits (IQ3_S, IQ4_XS, Q4_K, Q5_K) y media de 8 bits (Q6_K, Q8_0); capas de normalizacion en FP32 |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT (licencia adicional del fine-tune y licencia del modelo base incluidas en el repositorio) |
| Formato de pesos | GGUF (dos ficheros de 1.680.365.216 B y 3.358.086.816 B) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 3.355.609.600 parametros derivado de sbintuitions/sarashina2.2-3b-instruct-v0.1, con estructura Llama. El ajuste se realizo con QLoRA (rango 32, alpha 64) sobre 469 articulos de la Wiki de Wplace Okinotorishima, adquiridos el 27 de diciembre de 2026. El corpus se proceso durante 2 epocas a nivel de texto y 15 epocas sobre pares de pregunta-respuesta extraidos del original; de 18.132 pares verificados se usaron 17.413 para el entrenamiento. Las QA proceden de generacion automatica con IA, reglas basadas en las tablas del original y re-verificacion de candidatos existentes, sin revision humana completa.

Tras el entrenamiento, las actualizaciones se fusionaron en los pesos base y se cuantizaron con llama.cpp b7099. La asignacion de formato por tensor se determino con estadisticas imatrix calculadas sobre las QA de entrenamiento, lo que produce ficheros con bit medias muy exactas (3,999985 y 7,999786). La model card advierte que, en algunos CPU, la variante Q4_K_M del modelo base GGUF puede ser mas rapida que la cuantizacion imatrix avg4.

## Capacidades

- Generacion de texto en japones y respuesta a preguntas factuales sobre el dominio de la Wiki de Wplace Okinotorishima.
- Respuesta a preguntas breves una a la vez, sin historial conversacional; el uso recomendado incluye incluir el nombre del objeto y el ano en la pregunta.
- Plantilla de chat con marcadores tipo Llama (`<|user|>`, `</s><|assistant|>`), sin modo de conversacion multi-turno.
- Inferencia totalmente local tras la descarga, sin busqueda en red ni adaptadores adicionales.
- Scales de cuantizacion intermedia (4 y 8 bits) para equilibrio entre tamano y fidelidad.
- No se documentan tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni etiquetas think.

## Casos de uso

- Consulta rapida de la wiki de dominio: un bot o CLI que recibe una pregunta en japones sobre Okinotorishima y devuelve una respuesta breve, con la ventaja de ejecutarse en CPU sin conexion gracias a las cuantizaciones de 4 y 8 bits.
- Integracion en herramientas de escritorio o instalacion local: con un fichero de 1,6 GB (media 4 bits) se puede empaquetar dentro de una aplicacion de escritorio para uso sin red.
- Demostraciones de fine-tuning vertical: ejemplo reproducible de adaptacion de un modelo de 3B a un corpus muy especifico con QLoRA y cuantizacion imatrix.
- Evaluacion comparativa de cuantizaciones: las tablas de aciertos exactos (74 vs 80 frente a BF16 en 100 preguntas) permiten medir la perdida de fidelidad al reducir a 4 bits.
- Pruebas de pipeline llama.cpp en CPU: con `-ngl 0 -t 6 -c 1024 -n 96 --temp 0` se dispone de una receta concreta y reproducible para validar entornos.
- Generacion de respuestas deterministas: el uso con temperatura 0 y repeat-penalty 1,0 permite pruebas unitarias estables en aplicaciones de control.
- Investigacion sobre riesgos: el modelo puede reproducir literalmente contenidos del corpus de entrenamiento, util para estudiar memorizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido habitual (MMLU, HumanEval, GSM8K, etc.). La model card proporciona en cambio una evaluacion especifica por dominio: numero de respuestas que coinciden exactamente con el texto original de la Wiki, con seleccion voraz de tokens y hasta 96 tokens de generacion.

| Formato | Oral 100 preguntas | Parafraseo 235 preguntas | Hechos de verificacion 335 preguntas | Articulos excluidos de QA 149 preguntas |
|---|---:|---:|---:|---:|
| BF16 fusionado | 79 | 234 | 91 | 23 |
| GGUF media 4 bits | 74 | 227 | 93 | 23 |
| GGUF media 8 bits | 80 | 233 | 90 | 22 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,7 GB para la cuantizacion media de 4 bits y aproximadamente 3,4 GB para la media de 8 bits, mas la cache KV segun la longitud de contexto.
- GPU recomendadas: cualquiera con al menos 4 GB despejados para la variante de 4 bits; 6 u 8 GB para la de 8 bits y mayor contexto. La model card se orienta a CPU con `-ngl 0`.
- Cabe en GPU de consumo: cualquier RTX con 4 GB o más para la variante de 4 bits, y GPUs de 6-8 GB o superiores para la de 8 bits.
- Opciones de despliegue: llama.cpp (recomendado, b7099 o posterior), obtencion con `hf download`; el modelo incluye el tag `endpoints_compatible`. No se documenta soporte especifico para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. La model card indica que algunas CPU pueden ser mas rapidas con Q4_K_M que con la variante imatrix avg4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OkiAI Sarashina 3B Avg GGUF | 3.355.609.600 | No disponible (ejemplos con 1024) | MIT | Repositorio GGUF propio | Especializado en la Wiki de Okinotorishima; idioma japones |
| ultimate-1113/OkiAI-Sarashina-3B | 3.355.609.600 | No disponible | MIT | BF16 fusionado | Mismo modelo sin cuantizar; base de esta ficha |
| ultimate-1113/OkiAI-Sarashina-3B-GGUF | 3.355.609.600 | No disponible | MIT | Repositorio GGUF | Version GGUF estandar (Q4_K_M mencionada) |
| ultimate-1113/OkiAI-Sarashina-3B-MLX-Avg4bit / Avg8bit | 3.355.609.600 | No disponible | MIT | Repositorios MLX | Mismos pesos en formato MLX para Apple |

El modelo base sbintuitions/sarashina2.2-3b-instruct-v0.1 no se ha comparado en rendimiento en la informacion disponible; la ficha enlaza al commit `796f0837...` del repositorio.

## Limitaciones y advertencias

- El contenido del dominio es ficticio: la model card advierte explicitamente que puede afirmar cosas que no aparecen en los articulos y confundir fechas o nombres de empresas; no es adecuado para verificar hechos del mundo real.
- Riesgo de alucinacion en preguntas fuera del dominio o ambiguas; conviene incluir el sujeto y el ano en la consulta.
- No se admite conversacion con historial: cada consulta debe ser independiente; el model card recomienda no reutilizar el historial.
- La Wiki y las QA no se incluyen en el repositorio, pero el modelo puede reproducir contenido del corpus de entrenamiento.
- El entrenamiento no se reviso manualmente al 100 %; los datos QA se generaron en parte con IA.
- Solo japones. No se documenta soporte multilingue ni de otros idiomas.
- La longitud de contexto no se declara; los ejemplos usan 1024 tokens.
- La licencia MIT cubre el modelo publicado; el fine-tune y el modelo base tienen licencias adicionales en el repositorio (LICENSE y LICENSE-Sarashina.txt) que deben revisarse antes de uso comercial.
- No se documenta soporte de tool calling, agentes ni vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-Avg-GGUF
- Modelo BF16 fusionado: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B
- Version GGUF estandar: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-GGUF
- Version MLX 4 bits: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-MLX-Avg4bit
- Version MLX 8 bits: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-MLX-Avg8bit
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-3b-instruct-v0.1/tree/796f0837319e8a52dce4e1cf65cfc642de7697d3
- Licencia adicional del fine-tune: ./LICENSE (en el repositorio)
- Licencia del modelo base: ./LICENSE-Sarashina.txt (en el repositorio)
- Sumas SHA-256: ./SHA256SUMS (en el repositorio)
