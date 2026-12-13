# sebekblessing/moss-base-qnn-8elite-gen5

## Resumen

MOSS-Image Base para la unidad neuronal del Snapdragon 8 Elite Gen 5 es una conversion movil del modelo de generacion de imagenes MOSS-Image Base del equipo OpenMOSS, empaquetada como binarios de contexto QNN para la NPU Hexagon v81. El autor de la conversion es sebekblessing, y el modelo resultante permite generar imagenes de 768x768 pixeles a partir de un prompt de texto directamente en un telefono Android, sin depender de la nube.

El paquete no es un unico fichero de pesos, sino un conjunto de artefactos especializados: un lector de prompts basado en Qwen 3.5 9B cuantizado a 4 bits en formato GGUF, los bloques del modelo de difusion compilados para la NPU, el decodificador de imagenes taef2 y los ficheros de configuracion del sampler. La inferencia se realiza en 30 pasos con guidance y prompt negativo, con un tiempo medido de 11 a 13 minutos por imagen en un dispositivo real.

La relevancia de esta ficha es doble: por un lado, documenta un caso practico de despliegue de un modelo de difusion de aproximadamente 7,9 mil millones de parametros en hardware movil; por otro, ilustra las limitaciones actuales de este tipo de conversiones, con latencias altas, dependencia estricta de una generacion concreta de SoC y una ausencia total de datos de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (base MOSS-Image Base) con lector de prompts Qwen 3.5 9B y decodificador taef2; compilado como binarios de contexto QNN para Hexagon v81 |
| Parametros totales | 7.936.684.544 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (pesos del modelo de dibujo en bloques de 32); Q4_K_M con importance matrix para el lector de prompts |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (lector), binarios QNN `.bin` (modelo de dibujo y decodificador), JSON/TXT de configuracion |

## Arquitectura y entrenamiento

El modelo subyacente es MOSS-Image Base, un modelo de difusion texto-a-imagen de aproximadamente 7,9 mil millones de parametros. La conversion no reentrena el modelo: toma los pesos originales, los convierte a ONNX, los cuantiza a 4 bits y los compila para la NPU Hexagon v81 del Snapdragon 8 Elite Gen 5. El pipeline se divide en dos etapas: primero un lector de prompts (Qwen 3.5 9B, cuantizado a Q4_K_M con importance matrix y ejecutado mediante llama.cpp en la propia NPU) que transforma el texto en representaciones internas, y despues el modelo de dibujo, distribuido en 42 bloques (`md0.bin` a `md41.bin`) con pesos de 4 bits en bloques de 32 y espacio reservado para LoRAs de hasta rango 32.

El proceso de generacion usa 30 pasos de muestreo con el sampler ER-SDE, guidance y prompt negativo, controlados por los ficheros `sigmas.txt`, `sampler.txt` y `guide.txt`. El decodificador de imagenes es taef2, el mismo que en el modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovacion tecnica principal de esta conversion es la comparticion del lector de prompts con la version para Snapdragon 8 Elite (Hexagon v79): en un telefono que ya tenga MOSS-Image, la descarga se reduce de 9,1 GB a 4,3 GB, y el lector se cierra antes de empezar a dibujar para que ambos modelos no coincidan en memoria.

## Capacidades

- Generacion de imagenes texto-a-imagen a 768x768 pixeles con 30 pasos de muestreo.
- Soporte de prompt negativo y de guidance para controlar la fidelidad al texto.
- Carga de LoRAs de hasta rango 32 por bloque, segun los slots definidos en `lora_slots.json`.
- Procesamiento de prompts en lenguaje natural mediante un lector basado en Qwen 3.5 9B.
- Ejecucion completamente local en la NPU del dispositivo, sin conexion a servicios externos.
- Integracion con la aplicacion Anima para Android, que gestiona la descarga y la orquestacion de los ficheros.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de imagenes offline en movilidad: el paquete permite crear ilustraciones de 768x768 sin conexion a internet, util en entornos con conectividad limitada o en los que la privacidad del prompt es critica, ya que todo el procesamiento ocurre en la NPU del telefono.
- Prototipado de aplicaciones de IA generativa en Android: la aplicacion Anima y los scripts de `build/` sirven como referencia para desarrolladores que quieran integrar un modelo de difusion cuantizado en una app movil con QNN.
- Personalizacion visual con LoRAs: los slots de LoRA de hasta rango 32 permiten adaptar el estilo de las imagenes (por ejemplo, un estilo corporativo o artistico concreto) sin recompilar el modelo completo, cargando el adaptador en los bloques correspondientes.
- Demostraciones y material educativo: el tiempo de 11 a 13 minutos por imagen hace que el modelo sea adecuado para talleres o demos en las que se explique el funcionamiento interno de un pipeline de difusion en hardware movil, no para produccion interactiva.
- Investigacion sobre cuantizacion y compilacion para NPU: los ficheros de build y la estructura por bloques permiten estudiar el impacto de la cuantizacion a 4 bits y de la compilacion QNN en la calidad de las imagenes generadas.
- Generacion de imagenes por lotes en segundo plano: en escenarios donde la latencia no es critica (por ejemplo, preparar un conjunto de ilustraciones durante la noche con el telefono cargando), el modelo puede procesar prompts de forma desatendida en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado es empirico: una imagen de 30 pasos tarda aproximadamente entre 11 y 13 minutos en un Snapdragon 8 Elite Gen 5 real. No se indican metricas como FID, CLIP score ni comparaciones cuantitativas con el modelo original.

## Requisitos de hardware

- SoC: exclusivamente Snapdragon 8 Elite Gen 5 con NPU Hexagon v81. No funciona en generaciones anteriores; para Snapdragon 8 Elite (Hexagon v79) existe una conversion separada (`moss-base-qnn-8elite`).
- Almacenamiento: aproximadamente 9,1 GB de descarga completa, o 4,3 GB si el dispositivo ya tiene MOSS-Image instalado y comparte el lector de prompts.
- Memoria: no se especifica la RAM necesaria; el diseno cierra el lector antes de iniciar el dibujo para no mantener ambos modelos en memoria simultaneamente.
- GPU de escritorio: no aplica; el paquete esta compilado para la NPU movil y no se distribuyen pesos en formatos como safetensors o GGUF completos para inference en GPU.
- Opciones de despliegue: aplicacion Anima para Android; los scripts de `build/` permiten reconstruir los ficheros desde los pesos originales.
- Latencia: 11 a 13 minutos por imagen de 30 pasos en el dispositivo de referencia. No se dispone de datos de throughput mas alla de este valor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sebekblessing/moss-base-qnn-8elite-gen5 | 7,9 B | 768x768, 30 pasos | Apache 2.0 | Hugging Face | Solo Hexagon v81; 11-13 min por imagen |
| sebekblessing/moss-base-qnn-8elite | no disponible | 768x768 | Apache 2.0 | Hugging Face | Variante para Hexagon v79 (Snapdragon 8 Elite) |
| OpenMOSS-Team/MOSS-Image-Base | 7,9 B | no disponible | Apache 2.0 | Hugging Face | Modelo original; pesos completos, no compilado para NPU |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo entre estas variantes.

## Limitaciones y advertencias

- Dependencia estricta de hardware: los binarios solo se ejecutan en Hexagon v81 (Snapdragon 8 Elite Gen 5); no hay compatibilidad con otras NPU ni con GPU de escritorio.
- Latencia elevada: 11 a 13 minutos por imagen de 30 pasos, lo que descarta el uso interactivo en tiempo real.
- Fidelidad reducida: el autor advierte que las imagenes pueden diferir ligeramente de las del modelo original debido a la cuantizacion a 4 bits y a la compilacion para la NPU.
- Ausencia de datos de benchmarks: no hay metricas objetivas de calidad (FID, CLIP score) ni comparaciones con el modelo base.
- Idiomas no documentados: se desconoce que idiomas soporta el lector de prompts y el modelo de dibujo.
- Riesgo de sesgos y alucinacion visual: al ser una conversion de un modelo de difusion, hereda los sesgos del dataset de entrenamiento original, no documentados en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base y de los componentes (Qwen 3.5 9B, taef2) que se distribuyen en el paquete.
- Dependencia de la aplicacion Anima: los ficheros estan disenados para esa app concreta; su uso fuera de ella requiere adaptar la orquestacion descrita en `manifest.json`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sebekblessing/moss-base-qnn-8elite-gen5
- Variante para Snapdragon 8 Elite (Hexagon v79): https://huggingface.co/sebekblessing/moss-base-qnn-8elite
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Aplicacion Anima para Android: https://github.com/adiirfan/anima-android
- Scripts de construccion: `build/README.md` dentro del repositorio de Hugging Face
