# NukeTorch/Nubotics

## Resumen

Nubotics es un modelo de robótica (visión-lenguaje-acción, VLA) publicado por NukeTorch y orientado específicamente a la inferencia en Apple Silicon. No entrena pesos propios todavía: empaqueta los pesos de NVIDIA GR00T N1.7 afinados sobre LIBERO-10 y los ejecuta mediante un motor propio (NukeTorch) que aplica tres optimizaciones: un "modelo ocular especulativo" destilado, cuantización int8 con dos exponentes y un flujo de acción resuelto en un solo paso de denoising.

El modelo recibe dos fotogramas de cámara, el estado del brazo robótico y una instrucción en lenguaje natural, y devuelve un bloque de 16 acciones. Su propuesta de valor es el rendimiento por vatio y por gigabyte de memoria en hardware de consumo: según el autor, 18,81 ms por llamada en un MacBook Pro M5 Max con 4,1 GB de RAM pico, frente a 349,3 ms y 27,1 GB del mismo checkpoint GR00T N1.7 ejecutado con la ruta Mac oficial de LeRobot.

La relevancia actual está en que permite ejecutar políticas VLA de forma local en un portátil, sin GPU de datacenter, y multiplexar hasta 16 robots independientes en una sola máquina. El repositorio ocupa 14,2 GB y declara 3.144.016.000 parámetros en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) derivada de NVIDIA GR00T N1.7, con modelo ocular especulativo destilado y flujo de accion de un paso |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 con dos escalas (por columna y por fila) en todas las capas lineales salvo la de entrada del modelo de accion, que queda en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (etiqueta `license:other`) |
| Formato de pesos | safetensors (`model.safetensors`, `policy_*_step_*.safetensors`), mas `nubotics.bin` propietario de NukeTorch |

## Arquitectura y entrenamiento

El modelo sigue el esquema de GR00T N1.7: un codificador visual y de lenguaje que procesa dos cámaras y la instrucción, y una cabeza de política que genera bloques de 16 acciones. Nubotics sustituye la parte de visión por un "modelo ocular" más rápido, destilado a partir de las propias salidas del modelo completo sobre episodios de entrenamiento de LIBERO-10 y validado contra el modelo completo antes de su publicación. El flujo de la política se resuelve en un único paso de denoising en lugar de los cuatro habituales.

La cuantización propietaria "two-exponent int8" asigna a cada valor dos escalas: una por columna, fijada a partir de los pesos y de activaciones calibradas una sola vez sobre fotogramas grabados, y otra por fila, calculada en tiempo de ejecución con el valor máximo de la fila. Según el autor, esto mantiene los productos de 8 bits próximos a los de 16 bits y permite ejecutar todo el modelo en 8 bits. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; los pesos actuales proceden del afinado de NVIDIA sobre LIBERO-10.

## Capacidades

- Generación de bloques de acción robótica: dada una instrucción, dos fotogramas de cámara y el estado del brazo, produce 16 acciones consecutivas.
- Control visuomotor de manipulación: evaluado en LIBERO-10, una suite de tareas de manipulación con instrucciones en lenguaje natural.
- Multitud de robots concurrentes: el servidor agrupa peticiones de distintos robots, cada una con su propia instrucción, en una sola llamada.
- Ejecución local en Apple Silicon sin GPU dedicada.
- Inferencia en 8 bits con precisión cercana a 16 bits según el autor.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, audio ni modo thinking.

## Casos de uso

- Laboratorio de robótica con varios brazos: un único MacBook Pro puede atender hasta 16 robots con tareas distintas, con respuestas por robot de 181,7 ms en el peor caso agregado, lo que simplifica la infraestructura frente a una GPU por robot.
- Prototipado rápido de políticas VLA: al caber en 4,1 GB de RAM pico, permite iterar sobre el mismo portátil donde se desarrolla, sin depender de un clúster.
- Línea de producción de bajo consumo: 0,90 J por bloque de acción y 48,8 W de potencia CPU+GPU hacen viable el control continuo en entornos con restricciones energéticas.
- Investigación en manipulación con LIBERO-10: sirve como referencia reproducible con un 89,2 % de éxito en 500 episodios, útil para comparar nuevas políticas sobre la misma base.
- Demostraciones y educación: la inferencia local en hardware de consumo facilita llevar robots manipuladores a aulas y ferias sin infraestructura cloud.
- Evaluación comparativa de cuantización: el esquema int8 de dos escalas puede estudiarse como técnica de compresión aplicable a otras políticas VLA.
- Despliegue embebido en estaciones de trabajo Mac: integración en pipelines de control en tiempo real a 20 pasos de control por segundo, con un bloque nuevo cada 8 pasos.

## Benchmarks y rendimiento

Datos publicados por el autor en un MacBook Pro M5 Max con 48 GB, macOS 27.2.1, una llamada a la vez:

| Metrica | Nubotics | GR00T N1.7 (ruta Mac oficial) | NVIDIA H100 + TensorRT |
|---|---:|---:|---:|
| Una llamada (mediana) | 18,81 ms | 349,3 ms | 22,9 ms |
| Bloques de accion por segundo | 53,2 | 2,86 | 43,7 |
| RAM pico | 4,1 GB | 27,1 GB | no disponible |
| Potencia CPU + GPU | 48,8 W | 24,0 W | no disponible |
| Energia por bloque de accion | 0,90 J | 8,38 J | no disponible |
| Exito en LIBERO-10 (500 episodios) | 89,2 % (446/500) | no disponible | no disponible |

Rendimiento agregado con varios robots en una sola llamada:

| Robots simultaneos | Bloques de accion por segundo (total) | Respuesta por robot |
|---:|---:|---:|
| 2 | 67,2 | 29,8 ms |
| 4 | 79,3 | 50,5 ms |
| 8 | 86,2 | 92,8 ms |
| 16 | 86,6 | 181,7 ms |

En carga sostenida con flujos de cámara reales de LIBERO-10, un robot alcanza 54,2 bloques por segundo a 18,4 ms de mediana y 1,11 bloques por julio; 16 robots con 8 tareas distintas sostienen 83,2 bloques por segundo a 194,0 ms de mediana y 1,46 bloques por julio con 8,0 GB de RAM pico. No se han publicado resultados de MMLU, HumanEval ni GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM/RAM estimada: 4,1 GB pico con un robot y 8,0 GB con 16 robots en el benchmark del autor; el repositorio completo ocupa 14,2 GB en disco.
- Hardware validado: MacBook Pro M5 Max con 48 GB y macOS 27.2.1; el autor lo presenta como modelo para Apple Silicon en general, sin lista cerrada de chips.
- GPU dedicadas: no se documenta soporte para A100, H100 ni RTX 4090 en la información disponible; la comparación con H100 es solo contra la cifra publicada por NVIDIA.
- Cabe en hardware de consumo Apple Silicon; no se confirma compatibilidad con GPU de consumo NVIDIA o AMD.
- Despliegue: motor propietario NukeTorch 1.0.5 con benchmark integrado y servidor multipetición; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 18,81 ms por llamada con un robot, 53,2 bloques por segundo, y hasta 86,6 bloques por segundo agregados con 16 robots.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nubotics | 3.144 M | no disponible | 18,81 ms por llamada, 89,2 % en LIBERO-10 | NVIDIA Open Model License | Hugging Face, 49 descargas |
| NVIDIA GR00T N1.7 (LIBERO-10) | no disponible en la informacion | no disponible | 349,3 ms en ruta Mac oficial; 22,9 ms en H100 con TensorRT | NVIDIA Open Model License / apache-2.0 segun fichero | Hugging Face (nvidia/gr00t17-lerobot-libero_10-640) |
| Qwen3-VL-2B-Instruct | no disponible en la informacion | no disponible | no disponible | Apache-2.0 | Hugging Face; usado solo como tokenizer |

La comparación directa más justa es contra el checkpoint base de NVIDIA, ya que Nubotics reutiliza sus pesos y solo cambia el motor de ejecución y la compresión. No se dispone de datos de otros modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- Los pesos no son propios: Nubotics ejecuta los pesos de NVIDIA GR00T N1.7 y queda sujeto a la NVIDIA Open Model License, con posibles restricciones para uso comercial que deben revisarse antes de producción.
- El componente `nubotics.bin` tiene licencia propia de NukeTorch, distinta de la de los pesos, lo que complica la redistribución.
- El 89,2 % de éxito en LIBERO-10 corresponde a simulación; no hay evidencia publicada de transferencia a robots físicos.
- Los benchmarks los publica el propio autor y no se han replicado de forma independiente; las comparaciones con H100 usan cifras de terceros en configuraciones distintas.
- El soporte se limita a Apple Silicon según la documentación; no hay garantías en otras plataformas.
- No se documentan sesgos, comportamiento multilingüe ni robustez ante instrucciones ambiguas.
- Riesgo de alucinación de acciones en escenarios fuera de distribución de LIBERO-10, dado el ajuste específico a esa suite.
- La cuantización int8 con calibración sobre fotogramas grabados puede degradar la precisión con cámaras o iluminación distintas a las de calibración.
- Proyecto con 0 likes y 49 descargas: madurez y soporte comunitario muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NukeTorch/Nubotics
- Modelo base: https://huggingface.co/nvidia/gr00t17-lerobot-libero_10-640
- GR00T N1.7 3B: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Tokenizer de origen: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Guía de despliegue de Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T/blob/main/scripts/deployment/README.md
- Informe de benchmark: https://nuketorch.ai/reports/nubotics-m5.pdf
- Vídeo demo: https://youtu.be/tctNRxkyYt8
- Vídeo con 8 robots y 8 instrucciones: https://youtu.be/mPabfuphjLg
