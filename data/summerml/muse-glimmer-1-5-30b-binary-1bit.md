# SummerML/Muse-Glimmer-1.5-30B-Binary-1bit

## Resumen

Muse-Glimmer-1.5-30B-Binary-1bit es una cuantizacion experimental de 1 bit del modelo base Muse-Glimmer-1.5-30B de Meta, publicada por SummerML el 31 de diciembre de 2026. La ficha no describe el modelo original mas alla de su condicion de base en BF16: no se documentan arquitectura, longitud de contexto, datos de entrenamiento ni capacidades. Lo unico que SummerML aporta es el formato de compresion, el manifiesto, el desempaquetador de referencia y las sumas de comprobacion.

El interes tecnico de esta publicacion es el formato de almacenamiento `MuseBinaryRowV1`: un bit de signo por peso y una magnitud compartida por fila (la media del valor absoluto en FP32, redondeada a BF16). El resultado ocupa 3.735.957.058 bytes (1,00373 bits por parametro) repartidos en cuatro ficheros y 1.436 tensores, lo que comprime un modelo de 30B hasta algo menos de 3,8 GB. Es, por tanto, un estudio de limites de compresion, no un checkpoint listo para produccion.

El propio autor advierte de una degradacion severa de la calidad y de que la salida generada puede ser incoherente. No existe cargador publico ni ruta de generacion: ni Sky ni los cargadores estandar de Transformers pueden consumir los ficheros empaquetados directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B de Meta; la cuantizacion no altera la topologia) |
| Parametros totales | 29.774.090.240 pesos con signo empaquetado, mas 4.475.008 escalas BF16 por fila y 2.536.448 parametros BF16 sin comprimir (modelo base de 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 1 bit binario por peso con escala BF16 compartida por fila (formato `MuseBinaryRowV1`); el modelo base esta en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con Muse Glimmer Usage Policy adicional del modelo base) |
| Formato de pesos | `signs.bin`, `scales.bin`, `raw.bin` y `manifest.json`; el script `unpack.py` genera un unico safetensors BF16 |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura del modelo base en la documentacion disponible. La model card solo identifica el checkpoint de origen (meta-models/Muse-Glimmer-1.5-30B, revision 4bc2b40) y confirma que la configuracion, el tokenizador, la plantilla de chat y los ficheros de procesador se conservan sin cambios respecto al upstream.

La innovacion tecnica de esta publicacion es exclusivamente el esquema de empaquetado. Para tensores de rango mayor o igual que dos, cada rebanada del primer eje se aplana en una fila en orden C; los bits de signo se empaquetan empezando por el bit menos significativo, con 1 indicando valor negativo, y cada fila termina en frontera de byte con los bits altos sobrantes a cero. En `scales.bin` se almacena un BF16 little-endian por fila, calculado como la media del valor absoluto en FP32 y redondeado a BF16. Los tensores de rango inferior a dos se guardan tal cual en BF16 en `raw.bin`. La decodificacion de cada elemento es `-scale` si el bit de signo esta activo y `+scale` en caso contrario.

La validacion reportada se limita a la fidelidad del formato: durante la conversion, cada signo desempaquetado coincidio con su bit de origen, y el error cuadratico de reconstruccion normalizado fue de 0,3766 sobre los tensores codificados en binario (suma de errores al cuadrado dividida por la suma de pesos al cuadrado del origen). El desempaquetador paso pruebas sinteticas de ida y vuelta con filas no alineadas a byte, ceros con signo, tensores de rango superior y fronteras de bloque. No consta ningun tipo de ajuste posterior (RLHF, DPO ni similar) en la informacion disponible.

## Capacidades

- No se han documentado capacidades funcionales del modelo en la informacion disponible; el autor indica explicitamente que la calidad de generacion, la precision multimodal y el rendimiento en tareas downstream no se han evaluado.
- No hay soporte de tool calling ni function calling documentado.
- No hay soporte de agentes ni de razonamiento multi-paso documentado.
- No hay informacion sobre capacidades multilingues.
- El autor advierte de que la salida generada puede ser incoherente, dado el error de reconstruccion de 0,3766.
- No existe ruta de inferencia: Sky no incluye cargador para este checkpoint binario y Transformers no puede leer los ficheros empaquetados directamente.
- El unico flujo soportado es la descarga, la verificacion con `SHA256SUMS` y el desempaquetado a BF16 en CPU mediante `unpack.py`, que no realiza inferencia.

## Casos de uso

- Estudio de limites de cuantizacion: reproducir la conversion y medir la degradacion real en tareas concretas, ya que el autor no ha evaluado generacion ni precision; el error de reconstruccion de 0,3766 sirve como linea base para comparar con otros esquemas.
- Investigacion en formatos de almacenamiento: usar `manifest.json` y los tres flujos binarios como referencia de un formato compacto documentado, con especificacion de empaquetado bit a bit y sumas de comprobacion.
- Benchmarking de decodificadores: implementar un cargador propio que lea `signs.bin` y `scales.bin` y comparar su velocidad y su fidelidad frente a alternativas como la cuantizacion de 4 bits de SummerML.
- Docencia sobre cuantizacion extrema: ilustrar con un caso real de 30B comprimido a 3,8 GB (1,00373 bits por parametro) por que una escala unica por fila descarta toda la informacion de magnitud interna.
- Verificacion de integridad de artefactos: emplear `SHA256SUMS` y el desempaquetador como ejemplo de pipeline de descarga y comprobacion reproducible en CPU con Python 3.10 o superior y NumPy.
- Analisis comparativo de esquemas: contrastar el binario de 1 bit con la publicacion SCL(4,2) de 4 bits del mismo autor, que es un formato independiente y no derivado de este.
- Pruebas de robustez de infraestructura: validar herramientas de conversion de tensores con las pruebas sinteticas de fronteras de byte, ceros con signo y tensores de rango superior descritas en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico indicador numerico es el error cuadratico de reconstruccion normalizado de 0,3766 sobre los tensores codificados en binario.

## Requisitos de hardware

- Almacenamiento: el checkpoint ocupa 3.735.957.058 bytes (unos 3,8 GB) en cuatro ficheros; el desempaquetado necesita al menos 60 GB adicionales de disco libre y no sobrescribe ficheros existentes.
- Inferencia: no disponible. El autor no documenta ruta de generacion, y el desempaquetador funciona en CPU y no ejecuta inferencia.
- Memoria para el desempaquetado: el resultado es un unico safetensors en BF16 derivado de un modelo de 30B, de modo que el proceso de escritura en streaming es en CPU; no consta una cifra de RAM recomendada en la informacion disponible.
- GPU recomendadas: no disponible.
- Ajuste en GPU de consumo: no disponible; la VRAM necesaria para servir el modelo desempaquetado en BF16 depende de una arquitectura que la ficha no documenta.
- Opciones de despliegue: no hay soporte en vLLM, llama.cpp, Ollama ni TGI; el unico camino descrito es `hf download` con huggingface_hub, `sha256sum -c SHA256SUMS` y `python unpack.py . model.safetensors`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Binary-1bit (SummerML) | 30B, pesos empaquetados a 1,00373 bits por parametro | no disponible | `MuseBinaryRowV1` (signs.bin, scales.bin, raw.bin) | Apache 2.0 | Experimental, sin ruta de inferencia |
| Muse-Glimmer-1.5-30B-SCL-4bit (SummerML) | 30B en cuantizacion de 4 bits con formato SCL(4,2) | no disponible | cuantizacion de 4 bits | Apache 2.0 | Publicado como formato independiente |
| Muse-Glimmer-1.5-30B (meta-models) | 30B en BF16 | no disponible | safetensors BF16 | Apache 2.0 (modelo base) | Checkpoint de referencia recomendado por el autor |

## Limitaciones y advertencias

- Calidad: el autor califica el resultado como experimento con degradacion severa de calidad, con 0,3766 de error de reconstruccion normalizado y riesgo de salida incoherente. No recomendable para ningun uso que exija comportamiento fiable.
- Perdida de informacion irreversible: el unpacker emite las aproximaciones cuantizadas en BF16; las magnitudes originales no se recuperan.
- Sin ruta de ejecucion: Sky no incluye cargador ni generacion para este binario y Transformers no lee los ficheros empaquetados. Implementar un cargador es responsabilidad del usuario.
- Sin evaluacion: generacion, precision multimodal y tareas downstream no se han medido; no hay datos de sesgo, alucinacion ni cobertura idiomatica.
- Restriccion de disco: el desempaquetado exige al menos 60 GB libres; si se interrumpe, hay que borrar el fichero de salida incompleto antes de reintentar.
- Licencia: Apache 2.0 para la conversion, con la Muse Glimmer Usage Policy del modelo base como capa adicional de uso responsable; los ficheros de configuracion, tokenizador, plantilla de chat y procesador provienen intactos del upstream y arrastran sus condiciones.
- Trazabilidad: la comprobacion de integridad depende de `SHA256SUMS` y de los cuatro ficheros del checkpoint; el tamano declarado excluye tokenizador, configuracion, desempaquetador y documentacion.
- Cero traccion comunitaria: el repositorio no registra ni descargas ni likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SummerML/Muse-Glimmer-1.5-30B-Binary-1bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revision upstream de configuracion y tokenizador: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Cuantizacion de 4 bits del mismo autor: https://huggingface.co/SummerML/Muse-Glimmer-1.5-30B-SCL-4bit
- Repositorio Sky: https://github.com/Summer110622/Sky
- Licencia Apache 2.0: https://huggingface.co/SummerML/Muse-Glimmer-1.5-30B-Binary-1bit/blob/main/LICENSE
- Politica de uso: https://huggingface.co/SummerML/Muse-Glimmer-1.5-30B-Binary-1bit/blob/main/USAGE_POLICY.md
