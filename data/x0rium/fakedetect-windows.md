# x0rium/fakedetect-windows

## Resumen

FakeDetect para Windows es una aplicacion de escritorio empaquetada como instalador para Windows x64 que implementa un detector local de texto generado por maquina en ruso e ingles. El repositorio, publicado por el usuario x0rium, no contiene pesos de un modelo en el sentido habitual, sino un binario ejecutable (FakeDetect-Setup-0.2.4-x64.exe, 3,29 GiB) que incluye el runtime ONNX Runtime y un modelo cuantizado a int8 para ejecucion en CPU y GPU NVIDIA. El modelo principal funciona sin conexion a internet y selecciona automaticamente el dispositivo de computo disponible.

El problema que resuelve es la deteccion de texto sintetico en entornos de escritorio donde no se desea enviar contenido a servicios en la nube. La aplicacion informa de un modo de ejecucion en CPU (recomendado con 16 GB de RAM) y otro acelerado por GPU, con degradacion automatica a CPU si CUDA no esta disponible. Se menciona ademas una segunda deteccion opcional basada en el modelo GigaCheck, que no se incluye en el instalador y requiere GPU NVIDIA.

La relevancia actual es limitada por su naturaleza cerrada: no se publican pesos en formato safetensors ni GGUF, no se documenta la arquitectura del clasificador, no hay benchmarks y la licencia no esta declarada. El repositorio ocupa 5,6 GB y no registra descargas ni likes en el momento de la consulta, lo que sugiere un proyecto reciente y de alcance reducido. El identificador de fecha de creacion (2026-10-06) resulta anomalo respecto a la fecha actual y debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de texto ejecutado con ONNX Runtime; no se documenta la topologia) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (segun etiquetas del repositorio) |
| Idiomas soportados | rusо (ru), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | no disponible; el artefacto distribuido es un instalador .exe con runtime ONNX Runtime embebido |
| Tamano del repositorio | 5,6 GB |
| Tamano del instalador | 3 533 504 248 bytes (3,29 GiB) |
| Plataforma | Windows 10 1809 o superior (x64); recomendado Windows 11 |
| Aceleracion | CPU y GPU NVIDIA (seleccion automatica de dispositivo) |
| Modelo auxiliar | GigaCheck, descarga opcional, requiere GPU NVIDIA |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del clasificador. Las etiquetas del repositorio indican el uso de ONNX Runtime con cuantizacion int8, lo que sugiere un modelo transformer o similar exportado a ONNX y optimizado para inferencia en CPU. No se documentan el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

La model card describe unicamente el empaquetado y el comportamiento de la aplicacion: un runtime CPU completo introducido en la version 0.2.4, degradacion automatica a CPU cuando no hay GPU NVIDIA o CUDA falla, y un segundo detector opcional (GigaCheck) que se descarga desde la interfaz y exige GPU. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento.

## Capacidades

- Deteccion de texto generado por maquina en ruso e ingles, segun las etiquetas y la descripcion del autor.
- Ejecucion local sin conexion a internet para el modelo principal.
- Seleccion automatica de dispositivo: CPU o GPU NVIDIA.
- Generacion de informes en HTML desde la interfaz, segun el registro de pruebas del autor.
- Descarga opcional e integrada del modelo auxiliar GigaCheck desde la propia aplicacion.
- Verificacion de integridad del instalador mediante SHA-256 y un manifiesto JSON adjunto.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso: se trata de un clasificador, no de un modelo generativo de proposito general.

## Casos de uso

- Moderacion de contenido en foros y comunidades en ruso e ingles: el detector puede ejecutarse localmente sobre mensajes entrantes para marcar posibles textos generados por IA sin enviar datos a terceros, lo que facilita el cumplimiento de politicas de privacidad.
- Verificacion editorial en redacciones: un periodista puede pasar articulos o comunicados recibidos por el clasificador antes de publicarlos, con un informe HTML como evidencia del analisis.
- Revision academica de trabajos: departamentos docentes pueden comprobar ensayos en ruso o ingles en equipos de escritorio estandar, dado que el modo CPU esta pensado para funcionar con 16 GB de RAM.
- Analisis forense de comunicaciones: equipos de seguridad pueden inspeccionar correos o mensajes sospechosos de forma offline en estaciones Windows aisladas, sin dependencia de servicios externos.
- Auditoria de contenidos generados en pipelines internos: empresas que producen texto con IA pueden usar el detector como control de calidad para etiquetar salidas sinteticas antes de su publicacion.
- Despliegue en entornos con GPU de consumo: en estaciones con NVIDIA RTX 4090 el autor reporta pruebas de analisis en GPU, lo que permite procesar lotes mayores con menor latencia que en CPU.
- Formacion y demostraciones: al ser un instalador autocontenido sin necesidad de Python, Git ni CUDA Toolkit, resulta util para talleres donde se quiera ilustrar la deteccion de texto sintetico sin configurar entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, F1 ni comparaciones con otros detectores. Solo se mencionan observaciones cualitativas: en CPU, los trabajos largos tardan varios minutos; en GPU, el analisis se acelera, aunque no se aportan cifras de latencia ni de throughput.

## Requisitos de hardware

- Sistema operativo: Windows 10 version 1809 o superior en x64; recomendado Windows 11.
- Memoria RAM: 16 GB recomendados para el modo CPU.
- GPU: NVIDIA opcional con driver actualizado; acelera la deteccion. El modelo auxiliar GigaCheck requiere GPU NVIDIA.
- Espacio en disco: al menos 12 GB libres durante la instalacion; aproximadamente 5 GB tras instalar.
- VRAM estimada: no disponible.
- GPUs recomendadas: no se especifican modelos concretos; el autor verifico el funcionamiento con una NVIDIA RTX 4090.
- Compatibilidad con GPU de consumo: probable en tarjetas NVIDIA con soporte CUDA, aunque no se detalla la VRAM minima.
- Opciones de despliegue: instalador Windows autocontenido con ONNX Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que en CPU los trabajos largos tardan varios minutos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros detectores de texto generado por IA, y las diferencias de formato (instalador cerrado frente a pesos abiertos) dificultan una comparacion directa con modelos publicados en Hugging Face.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso comercial, redistribucion ni modificacion; esto supone un riesgo juridico para produccion.
- Ausencia de pesos y de arquitectura documentada: imposible auditar el modelo, reproducir el entrenamiento o integrarlo en pipelines propios mas alla de la aplicacion de escritorio.
- Solo cubre ruso e ingles; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de falsos positivos y negativos inherente a cualquier detector de texto, agravado por la falta de benchmarks publicados.
- El instalador no esta firmado con Authenticode, por lo que Windows SmartScreen puede mostrar advertencias de editor desconocido; la verificacion debe hacerse manualmente con el SHA-256 indicado.
- Dependencia de la plataforma Windows x64: no hay versiones para Linux ni macOS.
- El modelo auxiliar GigaCheck no se incluye y exige GPU NVIDIA, lo que limita su uso en equipos sin tarjeta grafica dedicada.
- Las fechas del repositorio (creacion en octubre de 2026) resultan anomalas y conviene tratarlas con escepticismo.
- Sin descargas ni likes registrados: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/x0rium/fakedetect-windows
- Instalador FakeDetect 0.2.4 para Windows x64: https://huggingface.co/x0rium/fakedetect-windows/resolve/main/FakeDetect-Setup-0.2.4-x64.exe?download=true
- Contacto del autor: nz123@rambler.ru
