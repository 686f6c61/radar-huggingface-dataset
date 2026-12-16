# zarqankhn/actiderm-medgemma-1.5-4b-gguf

## Resumen

ActiDerm-MedGemma-1.5-4B (GGUF + vision) es un empaquetado en formato GGUF del modelo vision-lenguaje Sunny-MedGemma, un fine-tune de google/medgemma-1.5-4b-it orientado a la extraccion de descripciones dermatologicas estructuradas a partir de fotografias de piel y etiquetas de protector solar. Lo publica el usuario zarqankhn como parte del proyecto ActiDerm, una aplicacion Flutter para Android e iOS que funciona de forma completamente offline y privada.

El modelo combina un decodificador de texto Gemma 3 4B con una torre de vision SigLIP, y se ejecuta mediante llama.cpp con soporte `mtmd` (multimodal). El objetivo del fine-tune es que el modelo responda a prompts muy cortos (`skin extract` y `sunscreen extract`) con JSON limpio y estructurado, en lugar de largas advertencias medicas.

Es relevante porque demuestra un caso de uso concreto de IA multimodal en dispositivo (on-device) para salud personal: sin llamadas a la nube, sin Python y con un tamano total de unos 3,3 GB, lo que permite ejecutarlo en telefonos Android arm64-v8a. No es un dispositivo medico ni un modelo diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma3ForConditionalGeneration (decodificador de texto Gemma 3 4B + torre de vision SigLIP) |
| Parametros totales | 3.880.263.168 (~3,88 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuracion de ejemplo de la app (nCtx: 4096) |
| Tipos de cuantizacion | Q4_K_M para el decodificador de texto; f16 para el proyector de vision (mmproj) |
| Idiomas soportados | en (ingles) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (dos ficheros: decodificador Q4_K_M de ~2,5 GB y mmproj f16 de ~0,85 GB) |

## Arquitectura y entrenamiento

El modelo base es google/medgemma-1.5-4b-it, de tipo Gemma3ForConditionalGeneration, que empareja un decodificador de texto Gemma 3 4B con una torre de vision SigLIP. Sobre esa base, Daniel Bourke realizo un fine-tune supervisado con el dataset Sunny (mrdbourke/sunny-skin-and-sunscreen-extract-1k), en el que se congelo la torre de vision y se ajustaron el proyector multimodal y el modelo de lenguaje. El objetivo era que el modelo respondiera a prompts muy breves (`skin extract`, `sunscreen extract`) con JSON estructurado en lugar de disclaimers extensos.

La conversion a GGUF se realizo con `convert_hf_to_gguf.py` a f16 y despues con `llama-quantize` a Q4_K_M para el decodificador de texto; el proyector de vision se exporto con `--mmproj` en f16. El conjunto de entrenamiento ronda las 1,1k muestras, compuesto por recortes de ISIC-2024 y fotos reales de protectores solares. No se menciona el uso de RLHF ni DPO en la informacion disponible. La ejecucion se realiza con llama.cpp y `mtmd`, sin llamadas a la nube ni dependencias de Python.

## Capacidades

- Generacion de texto multimodal: recibe una imagen y un prompt de texto y devuelve una descripcion estructurada en JSON.
- Extraccion dermatologica: describe tipo de lesion, color, simetria, bordes, textura y resumen a partir de una foto de piel.
- Extraccion de etiquetas de protector solar: procesa fotos de etiquetas de productos de proteccion solar.
- Salida estructurada en JSON: el fine-tune esta orientado a producir JSON limpio y exportable.
- Ejecucion en dispositivo (on-device): funciona en Android arm64-v8a mediante llama_cpp_dart y en iOS mediante la variante MLX 4-bit del fine-tune original.
- Funcionamiento offline: no requiere conexion a red ni servicios en la nube.
- Soporte multimodal de imagen y texto con llama.cpp `mtmd`.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles (idioma declarado: en).

## Casos de uso

- Seguimiento personal de la piel: el usuario fotografia una lesion y el modelo devuelve un JSON con tipo, color, simetria, bordes y textura, que la app almacena para comparar su evolucion a lo largo del tiempo.
- Registro estructurado de notas dermatologicas: la salida JSON se puede exportar como informe para llevar a una consulta con un clinico, gracias a que el modelo produce campos consistentes y parseables.
- Analisis de etiquetas de protector solar: el modelo procesa una foto de la etiqueta y extrae informacion del producto con el prompt `sunscreen extract`, util para llevar un registro de productos usados.
- Aplicacion movil offline con privacidad: al ejecutarse en el dispositivo con llama.cpp y `mtmd`, las imagenes de piel no salen del telefono, lo que resulta adecuado para datos sensibles de salud.
- Prototipado de pipelines multimodales en movil: sirve como referencia tecnica para integrar un modelo vision-lenguaje GGUF en Flutter mediante llama_cpp_dart y el template de chat de Gemma.
- Investigacion y evaluacion de fine-tunes medicos: el empaquetado GGUF permite reproducir el comportamiento del fine-tune Sunny en entornos locales sin GPU dedicada, para comparar con el modelo base MedGemma.
- Educacion y demostraciones: permite mostrar en un telefono como un modelo de ~4B con vision puede generar descripciones estructuradas de imagenes con prompts muy cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el empaquetado ocupa unos 3,3 GB en disco (decodificador Q4_K_M de ~2,5 GB y mmproj f16 de ~0,85 GB); la memoria necesaria en ejecucion es del orden de esos 3,3 GB mas el contexto, aunque no se proporciona una cifra exacta.
- GPU recomendadas: no se indican GPU de escritorio; el objetivo declarado es ejecucion en dispositivo movil (Android arm64-v8a, iOS con MLX 4-bit).
- Cabe en GPU de consumo: por tamano (Q4_K_M de ~2,5 GB) es compatible con GPUs de consumo con 6-8 GB de VRAM o mas, aunque el autor no lo documenta.
- Opciones de despliegue: llama.cpp con `mtmd` (CLI `llama-mtmd-cli`), llama_cpp_dart en Android, y la variante MLX 4-bit para iOS.
- Latencia y throughput estimados: no disponible.
- Parametros de muestreo recomendados por el autor: temperature 0.5, top_p 0.95, top_k 64, hasta 2048 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ActiDerm-MedGemma-1.5-4B GGUF | ~3,88B | 4096 (config app) | Si (SigLIP) | gemma | GGUF en HF |
| google/medgemma-1.5-4b-it | ~4B | no disponible | Si | gemma | HF |
| mrdbourke/sunny-medgemma-1.5-4b-finetune | ~4B | no disponible | Si | gemma | HF (PyTorch) |
| mrdbourke/sunny-medgemma-1.5-4b-finetune-mlx-4bit | ~4B | no disponible | Si | gemma | HF (MLX, iOS) |

Los tres modelos comparables son la base y el fine-tune original del mismo proyecto; este repositorio solo anade la conversion y el empaquetado GGUF para llama.cpp en movil. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico: no diagnostica, no triajea y no da consejo medico; es una ayuda de seguimiento y registro.
- Sesgo de tono de piel: el fine-tune se entreno y evaluo con tonos de piel claros por los autores originales.
- Sin entrenamiento con negativos duros: el modelo intentara extraer informacion de cualquier imagen, incluso si no contiene una lesion o etiqueta relevante.
- La cuantizacion Q4 puede reducir ligeramente la calidad en generaciones largas.
- El modelo solo soporta ingles.
- El orden del prompt importa: la imagen debe ir antes del texto y se deben usar los prompts exactos `skin extract` y `sunscreen extract`; no enviar instrucciones largas.
- Licencia Gemma Terms of Use: hay que revisar las restricciones de uso comercial de la licencia Gemma antes de desplegarlo en produccion.
- El conjunto de entrenamiento es pequeno (~1,1k muestras), lo que limita la generalizacion.
- Riesgo de alucinacion en descripciones de imagenes ambiguas o de baja resolucion; el propio ejemplo incluye el campo `texture` como "Undetermined due to image resolution or focus".

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zarqankhn/actiderm-medgemma-1.5-4b-gguf
- Proyecto ActiDerm (app y codigo): https://github.com/kashifkhn/actiderm
- Proyecto Sunny (app iOS e investigacion): https://github.com/mrdbourke/sunny
- Writeup en Kaggle: https://kaggle.com/competitions/med-gemma-impact-challenge/writeups/sunny-private-skin-health-tracker
- Fine-tune en PyTorch: https://huggingface.co/mrdbourke/sunny-medgemma-1.5-4b-finetune
- Fine-tune MLX 4-bit para iOS: https://huggingface.co/mrdbourke/sunny-medgemma-1.5-4b-finetune-mlx-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/mrdbourke/sunny-skin-and-sunscreen-extract-1k
- Modelo base: https://huggingface.co/google/medgemma-1.5-4b-it
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paquete llama_cpp_dart: https://pub.dev/packages/llama_cpp_dart
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
