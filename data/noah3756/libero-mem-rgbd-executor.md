# noah3756/LIBERO-Mem-RGBD-Executor

## Resumen

LIBERO-Mem-RGBD-Executor es un repositorio publicado en Hugging Face con la etiqueta de pipeline `robotics` que contiene el ejecutor RGB-D empleado en un protocolo de evaluacion concreto (denominado 78/100) sobre el benchmark LIBERO-Mem. Lo desarrolla el usuario noah3756 y no consiste en un checkpoint de pesos entrenado, sino en un arbol de codigo congelado, el protocolo de evaluacion y los registros de dependencias que constituyen el componente "S1" del protocolo.

El repositorio surge porque el protocolo final utiliza un ejecutor RGB-D en lugar de un checkpoint pi0.5 S1 entrenado, y el autor preserva ese ejecutor, el arbol de codigo fuente congelado, el protocolo y los registros de dependencias como componente S1, explicitamente sin pesos S1 fabricados. El protocolo incluye un mapa `code_sha256` completo verificado contra la instantanea local congelada.

Su relevancia es acotada pero concreta: sirve como referencia reproducible para quien quiera inspeccionar o reproducir la ejecucion cerrada del protocolo 78/100 sobre LIBERO-Mem. El repositorio no incluye el dataset ni los assets del simulador, no arranca ningun entorno ni robot, y las rutas, direcciones de servicio y sockets del `original_runtime` y del `protocol.json` son historicas y deben reconfigurarse para una maquina nueva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene codigo y protocolo, no un checkpoint de red neuronal; el componente es un ejecutor RGB-D) |
| Parametros totales | no disponible (sin pesos entrenados en el repositorio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene codigo fuente Python, `protocol.json` y ficheros de requisitos, no pesos en safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red neuronal propia ni contiene un modelo entrenado. Su componente principal es el codigo del ejecutor RGB-D, cuya implementacion primaria se encuentra en `source/harness/envs/libero_rgbd.py`, con el runner `source/scripts/run_libero_closed_loop.py`. El arbol de codigo fuente congelado incluye ademas adaptadores compartidos del framework seleccionado mediante `protocol.json`, que escoge la ruta RGB-D.

No se documenta ningun proceso de entrenamiento, numero de tokens, composicion de dataset ni tecnicas de RLHF/DPO. El autor indica expresamente que no hay pesos S1 fabricados y que el protocolo final usa el ejecutor RGB-D en vez de un checkpoint pi0.5 S1 entrenado. La reproducibilidad se apoya en la verificacion del mapa `code_sha256` del protocolo contra la instantanea local congelada.

Las dependencias del ejecutor incluyen el simulador y los assets e estados iniciales de LIBERO-Mem, MuJoCo/robosuite, Open3D, OpenCV, NumPy/SciPy, un servicio de percepcion SAM3 en ejecucion, el planificador y el evaluador final StartLux. La instalacion se realiza con `requirements/libero-rgbd.txt` y las versiones registradas estan en `requirements/installed-versions.txt`; el autor aclara que no se trata de un entorno Python copiado.

## Capacidades

- Ejecucion cerrada de tareas manipulativas sobre el benchmark LIBERO-Mem mediante un ejecutor RGB-D.
- Integracion con un servicio de percepcion SAM3 en ejecucion para la parte perceptiva.
- Planificacion dentro de un bucle de ejecucion cerrado gestionado por `run_libero_closed_loop.py`.
- Verificacion de integridad del codigo fuente congelado mediante el mapa `code_sha256` del protocolo.
- Preservacion de protocolo, registros de dependencias y entorno runtime historico como referencia reproducible.
- Soporte de evaluacion con el evaluador final StartLux enlazado en el repositorio.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision generativa, tool calling ni agentes conversacionales.

## Casos de uso

- Reproduccion del protocolo 78/100 sobre LIBERO-Mem: permite reejecutar el protocolo con la misma ruta RGB-D y verificar el hash de codigo fuente congelado antes de lanzar la evaluacion, lo que sirve para auditar resultados previos.
- Auditoria de integridad experimental: el mapa `code_sha256` verificado contra la instantanea permite comprobar que el codigo usado coincide exactamente con el del protocolo publicado, requisito habitual en revisiones de resultados de investigacion.
- Referencia de implementacion de ejecutores RGB-D: el fichero `libero_rgbd.py` sirve como base para quien necesite crear o adaptar un ejecutor RGB-D sobre entorno MuJoCo/robosuite con integracion Open3D y OpenCV.
- Analisis de dependencias de entrenamiento y evaluacion: los ficheros `libero-rgbd.txt` e `installed-versions.txt` permiten reconstruir el entorno con las versiones registradas y detectar incompatibilidades al migrar a una maquina nueva.
- Integracion con servicios de percepcion externos: el protocolo requiere un servicio SAM3 en ejecucion, por lo que el repositorio sirve como ejemplo de orquestacion entre un runner cerrado y un servicio de vision externo.
- Base para reconfigurar entornos en nueva infraestructura: al ser las rutas, direcciones y sockets historicos, permite documentar y rehacer la configuracion de `protocol.json` para una maquina distinta sin reentrenar nada.
- Evaluacion cruzada con el evaluador StartLux: puede emplearse junto al repositorio del evaluador final enlazado para reproducir la evaluacion de habilidades atomicas anotadas en LIBERO-Mem.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un protocolo calificado como "78/100", pero no desglosa metricas por tarea ni proporciona numeros comparables con otros modelos; no se ofrecen resultados de MMLU, HumanEval, GSM8K ni metricas de exito especificas de LIBERO-Mem.

## Requisitos de hardware

- No se especifican requisitos de VRAM para inferencia; al no haber checkpoint de pesos en el repositorio, no aplica la estimacion habitual por cuantizacion.
- Se necesita un entorno Python compatible con MuJoCo/robosuite, Open3D, OpenCV y NumPy/SciPy, segun las versiones registradas en `requirements/installed-versions.txt`.
- Se requiere un servicio de percepcion SAM3 en ejecucion, con la direccion configurada en `protocol.json`, lo que condiciona recursos de GPU o CPU adicionales no documentados.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras) ni si cabe en consumidoras; no disponible.
- No se detallan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI, ya que no aplican a un ejecutor de simulacion; el despliegue consiste en instalar los requisitos y ejecutar `run_libero_closed_loop.py`.
- Latencia y throughput estimados: no disponibles.
- El repositorio no incluye el directorio del dataset ni los assets del simulador, y no se arranco ningun entorno ni robot durante la publicacion.

## Comparativa con modelos similares

No hay modelos comparables en la informacion disponible. El repositorio es un componente de protocolo y codigo de ejecucion, no un modelo de pesos entrenado, por lo que la comparacion directa con otros checkpoints carece de sentido. Como referencias del ecosistema LIBERO-Mem enlazadas en la propia model card figuran el evaluador final `startlux-libero-mem-atomic-r32-step7200`, las anotaciones `LIBERO-Mem-Atomic-Skills-v5` y las demonstraciones oficiales `libero-mem/LIBERO-Mem`, pero no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- No es un modelo entrenado: el repositorio no contiene pesos S1 y el autor indica explicitamente que no hay pesos S1 fabricados. No debe emplearse como checkpoint de inferencia generica.
- Licencia no disponible: sin terminos claros para uso comercial o redistribucion.
- El dataset y los assets del simulador no estan incluidos en el repositorio y deben obtenerse por separado.
- Las rutas, direcciones de modelo/servicio y sockets del `original_runtime` y `protocol.json` son historicas: si no se reconfiguran para la maquina nueva, la ejecucion fallara.
- La ejecucion depende de un servicio SAM3 en funcionamiento, un planificador y el evaluador final StartLux, lo que introduce dependencias externas no autocontenidas.
- Las versiones de dependencias estan fijadas en `requirements/installed-versions.txt`; el entorno copiado no se distribuye, por lo que puede haber incompatibilidades con versiones distintas de MuJoCo, robosuite, Open3D u OpenCV.
- No se han publicado benchmarks ni metricas de exito desglosadas, lo que impide validar por cuenta propia el 78/100 mencionado salvo reejecutando el protocolo completo.
- No se arranco ningun entorno ni robot como parte de la publicacion, por lo que la ejecucion end-to-end no esta garantizada sin configuracion adicional.
- No hay informe de sesgos, alucinaciones ni limitaciones multilingues porque no aplican a un componente de simulacion, pero tampoco se documentan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/noah3756/LIBERO-Mem-RGBD-Executor
- Evaluador final StartLux: https://huggingface.co/noah3756/startlux-libero-mem-atomic-r32-step7200
- Anotaciones finales LIBERO-Mem-Atomic-Skills-v5: https://huggingface.co/datasets/noah3756/LIBERO-Mem-Atomic-Skills-v5
- Demonstraciones oficiales LIBERO-Mem: https://huggingface.co/datasets/libero-mem/LIBERO-Mem
