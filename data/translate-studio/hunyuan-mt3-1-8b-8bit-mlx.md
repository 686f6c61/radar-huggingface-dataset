# translate-studio/Hunyuan-MT3-1.8B-8bit-MLX

## Resumen

Hunyuan-MT3-1.8B-8bit-MLX es una cuantización de 8 bits del modelo de traducción `tencent/Hy-MT3-1.8B` de Tencent, publicada por el usuario translate-studio en formato MLX para su ejecución en Apple Silicon. El repositorio no introduce cambios de arquitectura, tokenizador ni formato de prompt: únicamente recuantiza los pesos liberados del modelo base con `mlx_lm convert -q --q-bits 8 --q-group-size 64`, lo que reduce el tamaño del checkpoint a aproximadamente 1,9 GB.

El modelo resuelve traducción automática multilingüe en dispositivo, sin servidor ni cuenta de usuario. Su relevancia práctica está en que permite ejecutar un modelo de traducción de 1.791 millones de parámetros directamente en iPhone y iPad a través de la aplicación Translate Studio, algo que con los pesos en precisión completa resultaría poco viable en términos de memoria y latencia.

Al tratarse de una recuantización, sus capacidades, idiomas soportados y limitaciones heredan las del modelo base de Tencent. La ficha se centra en lo que el repositorio documenta explícitamente y marca como no disponible cualquier dato que no aparezca en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso, según tag `hunyuan_v1_dense`) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group size 64, affine (MLX) |
| Idiomas soportados | multilingüe (lista concreta no disponible en la información proporcionada) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX `safetensors` |
| Tamano del repositorio | ~1,9 GB |
| Libreria | mlx |
| Modelo base | tencent/Hy-MT3-1.8B |

## Arquitectura y entrenamiento

La arquitectura corresponde a `hunyuan_v1_dense`, un transformer denso de aproximadamente 1.791 millones de parámetros. El repositorio no documenta detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO; esa información, si existe, estaría en la model card de `tencent/Hy-MT3-1.8B`, no en esta recuantización.

La única innovación técnica atribuible a este repositorio es la cuantización: pesos en 8 bits con group size 64 y esquema affine, generados con `mlx_lm convert`. El modelo no tiene system prompt; se emplea una instrucción de traducción con el nombre en inglés del idioma destino, del tipo "Translate the following text into {target_lang}..." seguida del texto fuente, y se espera únicamente el resultado traducido sin explicaciones adicionales.

## Capacidades

- Traducción automática multilingüe de texto (pipeline `translation`).
- Traducción de fotos en la app Translate Studio, según indica la model card (la capacidad de visión pertenece a la app, no se documenta como capacidad del modelo).
- Ejecución en dispositivo en Apple Silicon (iPhone, iPad) mediante MLX.
- Formato de prompt específico de traducción con instrucción de idioma destino; no se documenta soporte de tool calling, agentes, modo thinking ni audio.
- Capacidades multilingües: el tag de idioma es `multilingual`, sin lista concreta en la información disponible.

## Casos de uso

- Traducción en dispositivo en iOS: integrado en Translate Studio, el modelo traduce texto y fotos sin conexión a un servidor, lo que es adecuado para privacidad y uso offline.
- Aplicaciones de viaje sin conectividad: al ejecutarse en iPhone o iPad con MLX, permite traducción local en entornos con red limitada o inexistente.
- Procesamiento de documentos sensibles: al no requerir servidor ni cuenta, el texto no sale del dispositivo, lo que encaja en flujos con requisitos de confidencialidad.
- Prototipado en Mac con Apple Silicon: el formato MLX y el tamaño de 1,9 GB facilitan pruebas locales de pipelines de traducción con `mlx_lm`.
- Traducción por lotes en estaciones de trabajo Mac: el checkpoint de 8 bits reduce el uso de memoria frente a los pesos completos, lo que permite procesar colas de segmentos en hardware de consumo.
- Integración en apps de terceros para iOS/macOS: al estar bajo Apache 2.0, puede incorporarse en productos comerciales que usen MLX como runtime de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa ~1,9 GB, por lo que la inferencia en 8 bits requiere del orden de 2 GB de memoria, más overhead del runtime MLX (cifra exacta no disponible).
- Hardware objetivo: Apple Silicon (iPhone, iPad y Macs con chip de la serie M), según la model card.
- GPU NVIDIA (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX y está pensado para Apple Silicon; no se documenta soporte en CUDA.
- Despliegue: runtime MLX (`mlx_lm`); no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| translate-studio/Hunyuan-MT3-1.8B-8bit-MLX | 1,79 B | no disponible | MLX safetensors 8 bits | Apache 2.0 | Recuantización para Apple Silicon |
| tencent/Hy-MT3-1.8B | 1,79 B | no disponible | safetensors (precisión original) | Apache 2.0 | Modelo base; mayor tamaño en disco y memoria |
| Otros modelos de traducción de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- La cuantización a 8 bits puede introducir una degradación de calidad respecto al modelo base; el repositorio no publica evaluaciones comparativas.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de traducción, el riesgo principal es la fidelidad de la traducción y la omisión o adición de contenido.
- La lista concreta de idiomas soportados y la longitud de contexto no están disponibles en la información proporcionada; deben consultarse en la model card del modelo base.
- El modelo no tiene system prompt; usar otro formato de instrucción puede degradar los resultados.
- El formato MLX limita el despliegue a Apple Silicon; no se documenta compatibilidad con CUDA ni con runtimes como vLLM o llama.cpp.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución a Tencent y el aviso de licencia incluido en el repositorio.
- El repositorio tiene un uso muy bajo (45 descargas, 0 likes) y fue creado en noviembre de 2026; no hay evidencia comunitaria de validación en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/translate-studio/Hunyuan-MT3-1.8B-8bit-MLX
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Aplicación Translate Studio (App Store): https://apps.apple.com/app/id6790445523
