# SorenShi/ReTone

## Resumen

ReTone es un conjunto de pesos en formato ONNX publicado por SorenShi para la demo en navegador del proyecto ReTone, cuyo titulo completo es "Adapting Joint Impedance Beneath Frozen Humanoid Motion Trackers". No se trata de un modelo de lenguaje ni de un modelo generativo de proposito general: son grafos de control para un robot humanoide simulado (un Unitree G1) que combinan un rastreador de movimiento corporal completo congelado con un adaptador de impedancia de articulaciones entrenado por el autor.

El repositorio contiene tres tipos de artefactos: el rastreador SuperMimic exportado a ONNX (procedente de una reproduccion independiente, no de los pesos oficiales), el decodificador y el codificador GEAR-SONIC de NVIDIA en su rama `g1`, y los adaptadores propios de ReTone (`actor.onnx` y `fm.onnx`) para cada uno de los dos rastreadores. El tamano total del repositorio es de aproximadamente 0,1 GB, coherente con redes de politica de baja dimension para control motor.

La relevancia del proyecto es acotada pero tecnica: demuestra que es posible modificar el comportamiento de rigidez de un rastreador de movimiento humanoide ya entrenado y congelado sin reentrenarlo, mediante un adaptador que actua sobre las ganancias PD. Los grafos no constituyen un controlador autonomo; requieren el ensamblado de observaciones, el estimador de estado y el contrato de comandos implementados en el codigo JavaScript de la pagina del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de politica neuronal para control motor (rastreador de movimiento + adaptador de impedancia), exportadas a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de control robotico, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen grafos ONNX en precision original) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible; los ficheros del adaptador ReTone indican "not chosen yet" y se ofrecen solo para ejecutar la demo; los pesos de los rastreadores conservan las licencias de sus repositorios de origen |
| Formato de pesos | ONNX (ejecutables con ONNX Runtime Web) |

## Arquitectura y entrenamiento

El sistema se compone de dos capas. La primera es un rastreador de movimiento corporal completo congelado: para la variante SuperMimic, una politica que recibe una observacion de 930 dimensiones y un objetivo de 680 dimensiones y produce 29 acciones articulares, correspondiente al Unitree G1; para la variante SONIC, el codificador y decodificador de GEAR-SONIC publicados por NVIDIA dentro de GR00T-WholeBodyControl. La segunda capa es el adaptador ReTone, formado por un `actor.onnx` que ejecuta un paso de control con estado recurrente de entrada y salida, y un `fm.onnx` que actua como modelo forward nominal.

La innovacion declarada es la adaptacion de la impedancia articular por debajo de un rastreador congelado, es decir, modular las ganancias PD oficiales del rastreador sin modificar sus pesos. No se documentan en la informacion disponible el numero de tokens ni la composicion del dataset de entrenamiento, ni si se emplearon RLHF, DPO u otras tecnicas de alineacion, algo por otra parte ajeno a este tipo de modelos. Tampoco se detalla el algoritmo de aprendizaje del adaptador ni el volumen de datos de movimiento empleado.

## Capacidades

- Seguimiento de movimiento corporal completo en simulacion para un robot humanoide Unitree G1.
- Adaptacion de la rigidez e impedancia de las articulaciones bajo un rastreador congelado, mediante el adaptador ReTone.
- Ejecucion en navegador: los grafos estan preparados para ONNX Runtime Web con fisica MuJoCo compilada a WebAssembly.
- Modelo forward nominal (`fm.onnx`) para predecir la dinamica esperada del sistema bajo el adaptador.
- Soporte de dos rastreadores alternativos: SuperMimic (reproduccion independiente) y GEAR-SONIC (NVIDIA).
- Estado recurrente explicito entre pasos de control en el actor del adaptador.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, capacidades multilingues ni modo de razonamiento extendido.

## Casos de uso

- Demo interactiva en navegador: la pagina del proyecto descarga los ficheros ONNX y ejecuta la simulacion del G1 en el cliente, lo que permite probar el comportamiento del adaptador sin instalacion ni GPU dedicada.
- Investigacion en control de humanoides: sirve como banco de pruebas para estudiar como cambia la respuesta articular al variar la impedancia bajo un rastreador fijo, sin reentrenar el rastreador.
- Comparacion de rastreadores: al incluir adaptadores para SuperMimic y SONIC con la misma interfaz, permite contrastar el comportamiento de dos politicas de seguimiento bajo condiciones de impedancia equivalentes.
- Validacion de portabilidad de politicas: el par codificador/decodificador de SONIC en ONNX y la exportacion de SuperMimic facilitan verificar que una politica entrenada en Python mantiene su salida al ejecutarse en otro runtime.
- Prototipado de despliegue web de roboticos: el conjunto sirve de referencia para integrar inferencia ONNX y fisica Wasm en aplicaciones educativas o de divulgacion.
- Reproduccion de resultados: al estar el codigo de referencia en el paquete `retone_deploy`, los grafos permiten replicar experimentos del articulo en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio completo ocupa unos 0,1 GB, por lo que los grafos son de baja dimension y cabe esperar un consumo de memoria muy reducido, aunque no se documenta una cifra concreta.
- GPU recomendadas: no se especifican; el diseno apunta a ejecucion en el navegador del cliente mediante ONNX Runtime Web, sin requisito de GPU dedicada.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio, aunque no se confirma en la documentacion.
- Opciones de despliegue: ONNX Runtime Web (navegador) y, por extension del formato, ONNX Runtime en Python; el codigo de referencia es el paquete `retone_deploy`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReTone (este repositorio) | Adaptador de impedancia + rastreadores ONNX | no disponible | no aplica | no disponible (pendiente de eleccion) | Hugging Face, demo web |
| SuperMimic (reproduccion CuboiLeo) | Rastreador de movimiento humanoide | no disponible | no aplica | MIT (segun la model card) | GitHub |
| GEAR-SONIC (NVIDIA GR00T-WholeBodyControl) | Codificador/decodificador de control corporal completo | no disponible | no aplica | la del repositorio de NVIDIA | Repositorio de NVIDIA |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Los grafos no son un controlador autonomo: requieren el ensamblado de observaciones, el estimador de estado y el contrato de comandos implementados en el codigo de la pagina (`play/sim/*.js`) o en el paquete `retone_deploy`.
- La licencia del adaptador ReTone no esta elegida; hasta que se publique una, los ficheros se ofrecen unicamente para ejecutar la demo, lo que impide asumir uso comercial.
- Los pesos de los rastreadores conservan las licencias de sus repositorios de origen; en el caso de SuperMimic se trata de una reproduccion independiente y no de los pesos oficiales de los autores originales.
- El codificador SONIC incluido es un subgrafo de la rama `g1`; su equivalencia bit a bit con el grafo original solo se verifico en el modo 0 (seguimiento de referencia) sobre 200 entradas.
- El alcance esta limitado a un robot concreto (Unitree G1) y a un entorno simulado; no hay evidencia de transferencia a hardware real en la informacion disponible.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no procesa lenguaje natural; los riesgos relevantes son de validez del control y de fidelidad de la simulacion.
- No se especifican regimenes de entrenamiento, datos ni metricas de exito, lo que dificulta evaluar la robustez del adaptador fuera de la demo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SorenShi/ReTone
- Pagina del proyecto ReTone: https://sorenshi.github.io/retone/
- Reproduccion de SuperMimic: https://github.com/CuboiLeo/SuperMimic-Reproduced
- GEAR-SONIC / GR00T-WholeBodyControl (NVIDIA): no disponible en la informacion proporcionada
