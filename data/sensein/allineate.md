# sensein/allineate

## Resumen

`sensein/allineate` es un repositorio de pesos ONNX para Allineate, un banco de trabajo que se ejecuta en el navegador y que sirve para anotar y segmentar imagenes de microscopia de hoja de luz (light-sheet microscopy) de cerebro humano, procedentes del conjunto de datos DANDI 000108. Lo desarrolla Sensein, un equipo de investigacion en neurociencia, y el propio repositorio actua como registro de modelos: el navegador descarga los ficheros directamente desde Hugging Face y verifica el SHA-256 de cada uno contra el registro local antes de ejecutarlos con ONNX Runtime Web.

El modelo incluido en la model card es un U-Net 3D de linea base, exportado en ONNX en precision fp32 y fp16, entrenado con etiquetas generadas por programa (etiquetas debiles) para segmentacion volumetrica de tejido cerebral. No es un modelo de lenguaje ni un modelo multimodal: su dominio es exclusivamente la segmentacion de imagenes 3D de neurociencia, y su interes practico radica en que puede ejecutarse en el navegador sin servidor, lo que facilita la anotacion interactiva y la reproducibilidad en laboratorio.

La relevancia actual del proyecto es de nicho pero clara: ofrece un flujo de trabajo completo (anotacion, segmentacion y verificacion de integridad de pesos) para un caso de uso cientifico concreto, con licencia CC-BY-4.0 en los pesos y Apache 2.0 en el codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (red convolucional fully convolutional para segmentacion volumetrica) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentacion de imagenes, no de texto) |
| Tipos de cuantizacion | fp32 y fp16 (exportaciones ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 (pesos); Apache 2.0 (codigo del repositorio GitHub) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo documentado es un U-Net 3D de linea base, una red convolucional encoder-decoder con conexiones de salto, adecuada para segmentacion semantica de volumenes 3D. El repositorio contiene dos carpetas, una por ejecucion de entrenamiento: `unet3d-inlog/` corresponde a la segunda receta, que trabaja en unidades logaritmicas de intensidad y es la que documenta la model card; `unet3d-a100pre/` corresponde a la primera receta, en unidades normalizadas por adquisicion. Cada carpeta incluye las exportaciones ONNX en fp32 y fp16 junto con un fichero `SHA256SUMS`.

El entrenamiento se realizo sobre etiquetas generadas por programa (etiquetas debiles) derivadas del conjunto DANDI 000108. La model card advierte explicitamente de que la concordancia con esas etiquetas mide consistencia, no exactitud, y remite a la documentacion del repositorio para conocer que se valido y que no. No se proporcionan en la informacion disponible datos sobre numero de tokens, composicion del dataset, ni sobre tecnicas de ajuste como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Segmentacion volumetrica 3D de imagenes de microscopia de hoja de luz de cerebro humano.
- Anotacion asistida dentro de un banco de trabajo que se ejecuta en el navegador.
- Inferencia en cliente mediante ONNX Runtime Web, sin necesidad de servidor.
- Exportaciones en fp32 y fp16 para ajustar precision y tamano.
- Verificacion de integridad de pesos mediante SHA-256 contra un registro de modelos.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, soporte de agentes ni capacidades multilingues.

## Casos de uso

- Anotacion interactiva de volumenes cerebrales: el investigador carga una adquisicion de microscopia de hoja de luz en el navegador, el modelo propone una segmentacion 3D y el usuario corrige las regiones; la inferencia local con ONNX Runtime Web evita subir datos cientificos a un servidor externo.
- Reproducibilidad de experimentos: al fijar la URL de los pesos a un commit concreto y verificar el SHA-256 contra `demo/models/registry.json`, cualquier laboratorio puede reproducir exactamente la misma segmentacion sobre el mismo volumen.
- Curaduria de datos en DANDI 000108: el modelo sirve como primer filtro para detectar regiones de interes en volumenes anotados, reduciendo el trabajo manual antes de la revision experta.
- Comparacion de recetas de entrenamiento: las dos carpetas (`unet3d-inlog/` y `unet3d-a100pre/`) permiten evaluar en el mismo banco de trabajo el efecto de normalizar por adquisicion frente a trabajar en unidades logaritmicas de intensidad.
- Docencia y formacion en neuroimagen: al ejecutarse en el navegador y sin infraestructura, es adecuado para talleres donde los alumnos segmentan volumenes reales en sus propios equipos.
- Integracion en pipelines de analisis morfometrico: la salida de segmentacion puede alimentar calculos posteriores de volumen, densidad o forma de estructuras cerebrales dentro de un flujo de analisis cientifico.
- Despliegue en entornos con restricciones de privacidad: al no requerir envio de imagenes a la nube, encaja en laboratorios con politicas estrictas de tratamiento de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los modelos se entrenaron con etiquetas generadas por programa y que la concordancia con esas etiquetas mide consistencia, no exactitud; no se aportan metricas numericas (Dice, IoU u otras) en los datos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del tamano del volumen de entrada y de la exportacion (fp32 o fp16); no se especifican cifras en la informacion proporcionada.
- GPU recomendadas: no disponible. El modelo esta pensado para ejecutarse en el navegador con ONNX Runtime Web, por lo que puede funcionar sobre CPU o sobre la GPU del cliente mediante las APIs web disponibles.
- Compatibilidad con GPU de consumo: no se documenta una lista concreta; al ser un U-Net 3D de linea base y ejecutarse en cliente, el requisito principal es la memoria disponible en el navegador y el tamano del volumen, no una GPU concreta.
- Opciones de despliegue: ONNX Runtime Web en el navegador (flujo principal documentado); al estar en formato ONNX, tambien es tecnicamente desplegable con ONNX Runtime en servidor, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo de contexto cualitativo:

| Modelo | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| sensein/allineate (unet3d-inlog) | U-Net 3D para segmentacion de microscopia de hoja de luz | Volumenes 3D de cerebro humano (DANDI 000108) | CC-BY-4.0 (pesos), Apache 2.0 (codigo) | Hugging Face y GitHub de Sensein |
| Alternativas de segmentacion 3D | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con etiquetas generadas por programa (etiquetas debiles): la concordancia con esas etiquetas mide consistencia, no exactitud real frente a anotacion experta.
- No se documenta en la informacion disponible que se valido y que no; la model card remite a la documentacion del repositorio para ese detalle.
- Dominio muy restringido: solo microscopia de hoja de luz de cerebro humano del conjunto DANDI 000108; no se garantiza su comportamiento en otros tejidos, modalidades o resoluciones.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, razonamiento ni multilingues.
- Licencia CC-BY-4.0 en los pesos: permite uso comercial con atribucion, pero conviene revisar las obligaciones de atribucion y las condiciones del conjunto de datos DANDI 000108.
- El codigo del repositorio GitHub esta bajo Apache 2.0, distinta de la licencia de los pesos; hay que respetar ambas por separado.
- Las URLs de descarga deben fijarse a un commit concreto, no a `main`, para que la verificacion SHA-256 del registro siga siendo valida.
- El rendimiento en navegador depende del tamano del volumen y de la memoria disponible en el cliente; no se aportan cifras de latencia.

## Enlaces

- Hugging Face: https://huggingface.co/sensein/allineate
- Repositorio GitHub: https://github.com/sensein/allineate
- Model card del U-Net 3D de linea base: https://github.com/sensein/allineate/blob/main/docs/models/cards/unet3d_baseline.md
- Conjunto de datos DANDI 000108: https://dandiarchive.org/dandiset/000108
- Registro de modelos del banco de trabajo: `demo/models/registry.json` (en el repositorio GitHub)
