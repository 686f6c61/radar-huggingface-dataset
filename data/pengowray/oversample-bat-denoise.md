# pengowray/oversample-bat-denoise

## Resumen

Oversample bat-denoise v1 es una red neuronal convolucional de muy pequeno tamano (64.513 pesos, 264 KB en ONNX) disenada para reducir el ruido en grabaciones ultrasonicas de llamadas de ecolocalizacion de murcielagos. Lo desarrolla pengowray como componente del flujo de trabajo de la aplicacion Oversample (app.oversample.com), donde se descarga automaticamente al pulsar "Make Denoised Copy" en el menu de ruido. No es un modelo de lenguaje: es un estimador de ganancia espectral que opera sobre la STFT de la senal de audio.

La relevancia de este modelo es practica y acotada: resuelve el problema de la relacion senal-ruido en bioacustica de alta frecuencia, donde las llamadas de murcielago (250-500 kHz en los datos de entrenamiento) suelen quedar enterradas bajo ruido de fondo de la grabacion. Su arquitectura es una CNN pequena que predice una ganancia por bin de frecuencia, con un suelo de 0,1 que limita la atenuacion maxima a 20 dB.

Importante: el autor marca explicitamente este modelo como **superseded** (sustituido). El modelo [oversample-denoise](https://huggingface.co/pengowray/oversample-denoise) lo reemplaza con la misma forma y tamano de red, entrenado con grabaciones de murcielagos y aves. Este repositorio se mantiene unicamente porque versiones antiguas de Oversample siguen descargando el fichero desde aqui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (CNN) pequena sobre STFT; salida de ganancia por bin |
| Parametros totales | 64.513 pesos |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa bloques de 1.024 frames con 64 frames de contexto a cada lado |
| Tipos de cuantizacion | no disponible (fichero ONNX float32) |
| Idiomas soportados | no aplica (modelo de audio) |
| Licencia | no disponible |
| Formato de pesos | ONNX (opset 17), fichero `oversample-bat-denoise-v1.onnx` de 264 KB |
| Entrada | tensor `feat`, forma (1, 1, 257, frames), float32 |
| Salida | tensor `logit`, misma forma que la entrada |
| Resolucion espectral | STFT de 512 puntos, hop 128, ventana Hann periodica |
| Frecuencia de muestreo | sin remuestreo; opera a la tasa nativa del audio |
| Fecha de creacion | 14 de noviembre de 2026 |
| Ultima actualizacion | 16 de noviembre de 2026 |

## Arquitectura y entrenamiento

La red es una CNN convolucional que recibe una representacion logaritmica de magnitud de la STFT y devuelve un logit por bin tiempo-frecuencia, del que se deriva una ganancia multiplicativa. El preprocesado es especifico: primero se divide el audio por una escala de ruido calculada como la raiz cuadrada de la mediana de la potencia STFT sobre todos los frames y bins desde el bin 20, dividida por 11,536; despues se toma la STFT y se calculan las caracteristicas como `log(|Z| + 0,1)` menos la mediana temporal de cada bin, en bloques de 1.024 frames con 64 frames de contexto por lado. La ganancia final es `max(2 * sigmoid(logit) - 1, 0,1)`, se multiplica por la STFT, se invierte y se reescala por la escala de ruido. El suelo de 0,1 garantiza que se conserva el 10% de la entrada en todo momento, limitando la reduccion de ruido a 20 dB.

El entrenamiento uso grabaciones de murcielagos de xeno-canto a 250-500 kHz. La estrategia de sintesis de datos consistio en pegar llamadas fuertes (atenuadas para que su propio ruido quedase muy por debajo del ruido anadido) sobre tramos sin llamadas de otras grabaciones, y entrenar la red para recuperar las llamadas pegadas. En la funcion de perdida, una estimacion mas silenciosa que la llamada limpia contaba ocho veces mas, lo que sesga el modelo a preservar llamadas debiles. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, lo cual es coherente con la naturaleza del modelo.

## Capacidades

- Reduccion de ruido en grabaciones ultrasonicas de llamadas de ecolocalizacion de murcielagos.
- Estimacion de ganancia por bin tiempo-frecuencia sobre STFT de 512 puntos con hop 128.
- Operacion a la frecuencia de muestreo nativa del audio, sin remuestreo.
- Verificado visualmente a 192, 256, 384 y 500 kHz.
- Preservacion de sonidos intermitentes (insectos y otros) en lugar de eliminarlos.
- Conservacion preferente de llamadas debiles gracias al sesgo de la funcion de perdida.
- Integracion directa en la aplicacion Oversample mediante el fichero ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, vision ni audio en sentido generativo.

## Casos de uso

- Limpieza de archivos de bioacustica de murcielagos: aplicar el modelo sobre grabaciones de campo para reducir el ruido de fondo antes del analisis manual o automatico, aprovechando que opera a la tasa nativa sin remuestrear.
- Preprocesado en pipelines de deteccion de especies: usar la salida denoised como entrada a clasificadores de llamadas de murcielago, ya que el suelo de ganancia de 0,1 evita artefactos extremos que romperian detectores posteriores.
- Analisis de actividad de murcielagos en estudios de conservacion: mejorar la relacion senal-ruido de grabaciones nocturnas largas para facilitar el conteo de pasadas y la identificacion de especies.
- Uso dentro de la aplicacion Oversample: el flujo "Make Denoised Copy" del menu de ruido descarga y ejecuta este fichero ONNX directamente, sin configuracion adicional por parte del usuario.
- Investigacion sobre ruido en ultrasonidos: servir como referencia ligera (64.513 pesos) para comparar tecnicas de denoising espectral en el rango de 192-500 kHz.
- Despliegue en entornos con recursos limitados: al ser un ONNX de 264 KB, puede ejecutarse en CPU o en dispositivos embebidos junto a la captura de audio, sin necesidad de GPU.
- Preservacion de llamadas debiles en inventarios acusticos: el sesgo de la perdida hacia llamadas silenciosas lo hace adecuado para estudios donde las llamadas de baja amplitud son las que mas informacion aportan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una validacion cualitativa: comprobacion visual a 192, 256, 384 y 500 kHz, perdida de aproximadamente 2-3 dB en llamadas cercanas al nivel de ruido, y conservacion mayoritaria de sonidos intermitentes como insectos.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo tiene 64.513 pesos en float32 (unos 258 KB) y cabe en cualquier GPU, e incluso en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna (RTX 4090, A100, H100) lo ejecuta con holgura, pero no aporta ventaja frente a CPU para este tamano.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo e incluso en dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (formato nativo del fichero), integracion dentro de la aplicacion Oversample; no se documentan otros runners.
- Latencia y throughput estimados: no disponibles; dependen del numero de frames de audio y del backend ONNX elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Dominio | Licencia | Estado |
|---|---|---|---|---|---|
| oversample-bat-denoise (este) | 64.513 | ONNX | Murcielagos, 192-500 kHz | no disponible | Sustituido por oversample-denoise |
| oversample-denoise | misma forma y tamano | ONNX | Murcielagos y aves | no disponible | Activo, reemplaza a este |
| Otras alternativas de denoising bioacustico | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con su sucesor directo, oversample-denoise, que mantiene la misma arquitectura y tamano pero amplia el entrenamiento a grabaciones de aves ademas de murcielagos. No se dispone de informacion sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sustituido: el autor indica explicitamente que oversample-denoise lo reemplaza; no deberia elegirse para nuevos desarrollos.
- No probado por debajo de 192 kHz; su comportamiento fuera del rango 192-500 kHz es desconocido.
- Las llamadas cercanas al nivel de ruido pierden aproximadamente 2-3 dB, lo que puede afectar a la deteccion de senales muy debiles.
- Insectos y otros sonidos intermitentes se conservan en su mayoria en lugar de eliminarse; no es un eliminador selectivo de ruido no-murcielago.
- La reduccion de ruido esta acotada a 20 dB por el suelo de ganancia de 0,1, lo que limita su eficacia en grabaciones con ruido extremo.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de integrarlo en productos.
- Entrenado con grabaciones de xeno-canto a 250-500 kHz; puede generalizar mal a otras especies, regiones o condiciones de grabacion no representadas.
- No es un modelo de lenguaje ni un modelo generativo de audio: no admite prompts, tool calling ni razonamiento; cualquier expectativa en ese sentido es erronea.
- Riesgo de alucinacion no aplica en el sentido textual, pero la red puede reconstruir estructura espectral inexistente en pasajes dominados por ruido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pengowray/oversample-bat-denoise
- Modelo sucesor: https://huggingface.co/pengowray/oversample-denoise
- Aplicacion Oversample: https://app.oversample.com
- Fuente de grabaciones de entrenamiento: https://xeno-canto.org
