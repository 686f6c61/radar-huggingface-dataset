# Outlier-Ai/gemma-3-4b-it-MLX-4bit

## Resumen

`Outlier-Ai/gemma-3-4b-it-MLX-4bit` es una conversion a 4 bits del modelo instructivo `google/gemma-3-4b-it` de Google, empaquetada en formato MLX para su ejecucion en Apple Silicon (M1, M2, M3 y M4). La publica el equipo de Outlier, que la ofrece como conversion complementaria a los modelos que distribuye en su aplicacion de escritorio, no como modelo propio de su catalogo. Su funcion es ejecutar un modelo conversacional de 4.000 millones de parametros de forma completamente local en macOS, sin depender de la nube.

La relevancia de esta ficha radica en que permite desplegar Gemma 3 4B, un modelo con soporte de chat multi-turno, tool calling y 14 idiomas (incluido el espanol), con un repositorio de 2,2 GB y sin GPU dedicada: basta con memoria unificada de un Mac. La cuantizacion a 4 bits de MLX reduce aproximadamente a la cuarta parte el peso respecto a los pesos en bfloat16 del modelo original, a cambio de la perdida de precision habitual en este nivel de compresion. El modelo base es un transformer denso de la familia Gemma 3; el autor de la conversion no documenta detalles de arquitectura ni de entrenamiento, por lo que estos se remiten al modelo original.

Se trata de una version experimental publicada en abril de 2026 y actualizada en diciembre de 2026, con 102 descargas y 1 me gusta, cifras propias de una conversion reciente y de nicho. La licencia heredada es la `gemma` de Google, con sus condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de google/gemma-3-4b-it; detalle no disponible en la informacion) |
| Parametros totales | ~4.000 millones (segun el identificador del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (MLX 4-bit) |
| Idiomas soportados | 14: en, de, fr, es, it, pt, nl, pl, ro, cs, hu, sv, da, fi |
| Licencia | gemma (heredada del modelo base) |
| Formato de pesos | safetensors (formato MLX; libreria mlx-lm) |

## Arquitectura y entrenamiento

La conversion no modifica la arquitectura del modelo base `google/gemma-3-4b-it`, un transformer denso de aproximadamente 4.000 millones de parametros. El autor de la conversion no publica detalles sobre la arquitectura interna, el numero de capas, la atencion o el vocabulario; toda esa informacion reside en la model card del modelo original de Google.

Tampoco se documenta en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), ni el metodo exacto de cuantizacion aplicado por Outlier (por ejemplo, si se usa cuantizacion por grupos con pesos de escala en bfloat16 o el esquema QAT). El unico dato tecnico concreto de la conversion es el nivel de cuantizacion a 4 bits y el formato MLX, disenado para acelerar la inferencia a traves de Metal en chips Apple. El autor advierte de que las cifras mostradas en la model card provienen de experimentos internos y no de pruebas de lanzamiento.

## Capacidades

- Generacion de texto conversacional multi-turno con un modelo instructivo ajustado para seguir instrucciones.
- Soporte de tool calling y function calling, segun las etiquetas del modelo (`function-calling`, `tool-use`).
- Capacidades multilingues en 14 idiomas europeos, con espanol incluido.
- Ejecucion completamente local y offline en hardware Apple Silicon, sin envio de datos a la nube.
- Adecuado para edge AI y despliegue en dispositivos de consumo (MacBook Air, MacBook Pro, Mac Mini, Mac Studio).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido; si el modelo base las incluye, esta conversion no las anuncia.

## Casos de uso

- Asistente personal local en macOS: el modelo responde preguntas y mantiene conversaciones sin conexion, aprovechando la memoria unificada del Mac y sin traspasar datos a servidores externos; es adecuado por su tamano reducido y su licencia de uso local.
- Automatizacion de flujos con herramientas: gracias al soporte de tool calling, puede invocarse desde scripts o agentes en Python (via mlx-lm) para llamar a APIs locales, ejecutar comandos o consultar bases de datos en un servidor sin GPU.
- Privacidad en el tratamiento de documentos: procesar correos, notas o informes que no deben salir del equipo; el despliegue en local elimina el riesgo de fuga a terceros.
- Prototipado de aplicaciones de IA en Mac: desarrolladores que quieren integrar un chatbot en una aplicacion de escritorio con `mlx-lm` y validar el comportamiento del modelo antes de pasar a un despliegue en servidor.
- Traduccion y redaccion multilingue ligera: el modelo cubre 14 idiomas europeos, incluido el espanol, lo que permite traducir fragmentos o redactar textos breves en un portatil.
- Generacion de codigo asistida en editor local: respuestas a peticiones de codigo y explicaciones cortas con latencia baja en chip Apple, sin depender de servicios en la nube.
- Educacion y demostraciones: ejecutar demostraciones de un modelo instructivo de 4B en un aula o presentacion sin infraestructura de nube.
- No se recomienda para tareas de contextos muy largos ni para razonamiento complejo de multiples pasos: no se dispone de datos sobre la ventana de contexto de la version cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor advierte explicitamente de que las cifras que muestra en su model card proceden de experimentos internos y no de pruebas de lanzamiento, y no se ha facilitado ninguna tabla comparable.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 2,2 GB en disco; en inferencia se necesita memoria para los pesos cuantizados a 4 bits mas el espacio de la cache KV, que depende del contexto usado. No se dispone de una cifra de memoria de trabajo publicada; para un modelo de 4B en 4 bits es previsible un rango de unos 3-4 GB de memoria unificada, pero se trata de una estimacion, no de un dato del autor.
- GPU recomendadas: Apple Silicon con soporte Metal (M1, M2, M3, M4), tal como indican las etiquetas del modelo. No esta pensado para GPU NVIDIA, ya que depende de MLX.
- Cabe en GPU de consumo: si, en cualquier Mac con chip M1/M2/M3/M4 y memoria unificada suficiente (los modelos con 8 GB o mas deberian poder cargarlo; cifra exacta no disponible).
- Opciones de despliegue: `mlx-lm` (libreria oficial de inferencia para MLX) y la aplicacion Outlier para macOS/Windows; tambien se puede cargar desde Python con el paquete `mlx-lm`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual, al estar en formato MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Ai/gemma-3-4b-it-MLX-4bit | ~4B (identificador) | No disponible | 4 bits MLX | gemma | Hugging Face, mlx-lm, app Outlier |
| google/gemma-3-4b-it | ~4B (identificador) | No disponible | bfloat16 original | gemma | Hugging Face, Google AI |
| Outlier-Ai/gemma-3-27b-it-MLX-4bit | ~27B (identificador) | No disponible | 4 bits MLX | gemma | Hugging Face, misma conversion de Outlier |
| Outlier-Ai/Outlier-Nano-4B-MLX-4bit | 4B (en el nombre) | No disponible | 4 bits MLX | no disponible | Hugging Face, app Outlier (gratuito) |

Conclusion: la conversion de 4 bits de Gemma 3 4B ocupa el tramo de tamano menor de la familia Gemma 3 en MLX y es la alternativa local mas ligera frente a la conversion de 27B. La comparativa con otros modelos de 4B (por ejemplo, Qwen o Llama en versiones cuantizadas) no puede hacerse con datos de la informacion disponible.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: la conversion a 4 bits introduce errores de redondeo frente al modelo base en bfloat16; no se publcian mediciones de la degradacion en benchmark.
- Mayor riesgo de alucinacion en un modelo de 4B: los modelos pequenos generan con mas facilidad contenido incorrecto en temas especializados; no se ha documentado la tasa de alucinacion de esta version.
- Sesgos: no se documentan sesgos conocidos de esta conversion; los sesgos del modelo base de Google pueden persistir.
- Contexto e idioma: la longitud de contexto de la version cuantizada no se especifica; aunque el modelo base cubre 14 idiomas, el rendimiento puede ser desigual en los idiomas con menos datos.
- Licencia: hereda la licencia `gemma` de Google, que impone condiciones de uso (aceptacion de terminos, restricciones de uso prohibido) tanto para uso comercial como no comercial; hay que revisar la licencia antes de redistribuir o integrar en productos.
- Despliegue restringido: el formato MLX solo funciona en chips Apple; no se puede usar en Linux con GPU NVIDIA sin reconvertir el modelo.
- Advertencia del autor: la model card indica que las cifras mostradas provienen de experimentos internos y no de pruebas de lanzamiento; no debe tratarse como informacion verificada.
- No verificado: el recuento de parametros no ha sido verificado y no debe inferirse de el el tamano exacto de pesos o el uso de memoria.

## Enlaces

- [Hugging Face: Outlier-Ai/gemma-3-4b-it-MLX-4bit](https://huggingface.co/Outlier-Ai/gemma-3-4b-it-MLX-4bit)
- [Modelo base: google/gemma-3-4b-it](https://huggingface.co/google/gemma-3-4b-it)
- [Outlier (aplicacion)](https://outlier.host/?utm_source=huggingface&utm_medium=modelcard)
- [Benchmarks de Outlier](https://outlier.host/data/?utm_source=huggingface&utm_medium=modelcard)
- [Conversion hermana: gemma-3-27b-it (MLX 4-bit)](https://huggingface.co/Outlier-Ai/gemma-3-27b-it-MLX-4bit)
- [Conversion hermana: DeepSeek-R1-Distill-Qwen-7B (MLX 4-bit)](https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit)
- [Conversion hermana: Qwen3-Coder-30B-A3B-Instruct (MLX 4-bit)](https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit)
- [Conversion hermana: Outlier-Core-27B (MLX 4-bit)](https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit)
- [Conversion hermana: Outlier-Nano-4B (MLX 4-bit)](https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit)
