# smartbrains-cz/gemma-4-E2B-it-qat-mlx-4bit-g32

## Resumen

Gemma 4 E2B it QAT MLX 4-bit es una conversion a formato MLX del modelo instructivo Gemma 4 E2B de Google DeepMind, originalmente entrenado con cuantizacion consciente del entrenamiento (QAT) y publicado sin cuantizar. El autor de la conversion, smartbrains-cz, ha aplicado cuantizacion de 4 bits con tamano de grupo 32 mediante `mlx-lm`, obteniendo un checkpoint de 2,9 GB pensado para inferencia en dispositivos Apple silicon.

El modelo resuelve el problema de ejecutar un modelo de lenguaje instructivo de aproximadamente 4.600 millones de parametros en equipos de consumo con memoria unificada limitada, en este caso Macs con 8 GB o mas. Es la pieza que la aplicacion Dicavo descarga para generar resumenes privados de reuniones (sintesis, capitulos, puntos clave y decisiones) sin enviar datos a la nube.

La relevancia actual radica en que combina dos tecnicas: el entrenamiento QAT del modelo base, que preserva mejor la calidad bajo cuantizacion, y una conversion a 4 bits con grupo 32 que, segun el autor, mantiene mas calidad que el grupo 64 por defecto a costa de un tamano de pesos de 2,9 GB. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, variante E2B instructiva); detalles internos no disponibles |
| Parametros totales | 4.628.569.379 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con group size 32 (MLX); el modelo base es QAT q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it-qat-q4_0-unquantized`, un checkpoint instructivo de Google DeepMind entrenado con cuantizacion consciente del entrenamiento (QAT) y publicado sin cuantizar, lo que permite reconvertirlo a otros esquemas. La informacion disponible no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

La conversion realizada por smartbrains-cz no introduce fine-tuning ni adaptadores: unicamente transforma los pesos a MLX y los cuantiza con `mlx_lm convert`, usando `mlx-lm` 0.32.2 y `mlx` 0.32.5, con `--q-bits 4 --q-group-size 32`. El autor indica que el grupo 32 conserva mejor la calidad del checkpoint QAT que el grupo 64 por defecto, a cambio de un tamano de 2,9 GB. El repositorio incluye un fichero `SHA256SUMS` con el checksum de cada archivo.

## Capacidades

- Generacion de texto conversacional e instructiva, segun la etiqueta `text-generation` y `conversational` del repositorio.
- Generacion de resumenes estructurados: sintesis, capitulos, puntos clave y decisiones, que es el uso documentado por el autor en la aplicacion Dicavo.
- Ejecucion local en dispositivos Apple silicon mediante MLX, sin dependencia de servicios en la nube.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Resumen privado de reuniones en local: la aplicacion Dicavo descarga este checkpoint para generar sintesis, capitulos, puntos clave y decisiones directamente en el Mac del usuario, sin enviar transcripciones a servidores externos. Es adecuado por su tamano reducido y su naturaleza instructiva.
- Asistentes de escritorio con memoria unificada limitada: al ocupar 2,9 GB de pesos, puede cargarse en Macs con 8 GB de memoria y dejar margen para el resto del sistema y la aplicacion anfitriona.
- Procesamiento de documentos confidenciales: al ejecutarse en local, permite resumir contratos, actas o notas internas sin exponer el contenido a terceros, cumpliendo requisitos de privacidad estrictos.
- Prototipado rapido en ecosistema Apple: desarrolladores que ya usan `mlx-lm` pueden cargar el modelo con `load()` y validar flujos instructivos sin gestionar infraestructura GPU.
- Generacion de borradores y reescritura de texto: su caracter instructivo permite tareas de redaccion asistida, correccion y reformulacion en aplicaciones de productividad para macOS.
- Aplicaciones offline o con conectividad intermitente: al no requerir red una vez descargado, encaja en herramientas de campo, entornos air-gapped o escenarios con ancho de banda limitado.
- Base para experimentacion con cuantizacion: sirve como referencia para comparar la calidad de QAT q4_0 con la conversion MLX de grupo 32 frente a otras configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 2,9 GB solo para los pesos; con overhead de tokenizer, cache KV y runtime, se recomienda un minimo de 8 GB de memoria unificada, que es precisamente el requisito declarado por el autor para la aplicacion Dicavo.
- GPU recomendadas: Apple silicon (series M1, M2, M3, M4 y posteriores) con 8 GB o mas de memoria unificada. No esta pensado para GPU NVIDIA o AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en equipos Apple silicon de gama consumer con al menos 8 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (carga con `from mlx_lm import load, generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato MLX no es directamente compatible con ellos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| smartbrains-cz/gemma-4-E2B-it-qat-mlx-4bit-g32 | 4.628.569.379 | no disponible | MLX safetensors 4-bit g32 | Apache 2.0 | Conversion MLX para Apple silicon, 2,9 GB |
| google/gemma-4-E2B-it-qat-q4_0-unquantized | no disponible | no disponible | safetensors sin cuantizar | Apache 2.0 | Modelo base de Google DeepMind, entrenado con QAT |
| Otras conversiones MLX de Gemma 4 E2B | no disponible | no disponible | MLX | no disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion sobre alternativas comparables de otros autores en la misma categoria dentro de la documentacion facilitada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de calidad respecto al checkpoint sin cuantizar; el autor solo afirma que el grupo 32 la mitiga frente al grupo 64, sin cifras publicadas.
- No se declaran idiomas soportados, por lo que el rendimiento fuera del ingles o de los idiomas cubiertos por el modelo base no esta garantizado.
- No hay datos publicados de benchmarks, sesgos conocidos ni tasas de alucinacion para esta conversion concreta.
- El formato MLX limita el despliegue a hardware Apple silicon; no es portable a CUDA ni a motores como vLLM o llama.cpp sin reconversion.
- Aunque la licencia es Apache 2.0, el modelo base remite a la pagina de licencia de Gemma 4 de Google; conviene revisar los terminos de uso comercial del modelo original antes de desplegarlo en produccion.
- El repositorio tiene un uso muy bajo (41 descargas y 1 like en el momento de la consulta), por lo que la validacion por parte de la comunidad es escasa.
- La fecha de creacion del repositorio es el 29 de noviembre de 2026, lo que conviene tener en cuenta al evaluar su madurez y soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smartbrains-cz/gemma-4-E2B-it-qat-mlx-4bit-g32
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Pagina de licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Aplicacion Dicavo: https://dicavo.eu
