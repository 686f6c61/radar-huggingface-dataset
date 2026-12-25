# Xylolabs/Hy-Embodied-Apexio-1.0-m-hy05-Tenstorrent-Tensix

## Resumen

Hy-Embodied-Apexio-1.0-m-hy05-Tenstorrent-Tensix es una exportación cuantizada y empaquetada en tiles para aceleradores Tenstorrent Tensix del modelo tencent/Hy-Embodied-Apexio-1.0-m-hy05, un modelo de visión-lenguaje-acción (VLA) orientado a robótica y IA corpórea. La conversión la realiza el proyecto comunitario Xylolabs mediante su herramienta tensix-bfp-gptq, que transforma los pesos lineales del checkpoint original en formatos bfloat8_b y bfloat4_b compatibles con el stack TT-NN de Tenstorrent.

El modelo base pertenece a la familia Hy-Embodied-Apexio-1.0 de Tencent Robotics X, Futian Laboratory y Tencent Hy Team. Su núcleo PerAction es un Mixture-of-Transformers de 3,26B parámetros (ancho 1664, profundidad 28, 26 cabezas) con expertos de Percepción, Acción y Predicción, acoplado a un backbone de cognición HY-Embodied-0.5 (VLM MoT de 4B totales y 2,2B activos) que se lee como 32 tokens registro en secuencia. Está entrenado desde cero sobre el espacio estado-acción `pose100` de cuerpo completo (100 dimensiones), compartido entre morfologías, y sirve como punto de partida para post-entrenamiento en un robot concreto.

Su relevancia ahora es doble: por un lado, publica pesos para hardware Tenstorrent (Blackhole y Wormhole) con cuantización de 8 y 4,5 bits verificada en espacio de pesos; por otro, permite desplegar el modelo en aceleradores de bajo consumo sin pasar por GPU, algo poco habitual en la categoría VLA. La exportación cubre 845 matrices lineales empaquetadas; embeddings, MLPs de AdaLN/tiempo, MLPs de visión de ancho 4304, proyecciones de E/S de acción, normas y sesgos permanecen en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) VLA: núcleo PerAction (ancho 1664, profundidad 28, 26 cabezas) más Cognition-Sys1 HY-Embodied-0.5 (VLM MoT) |
| Parametros totales | 3,26B en PerAction más 4B en Cognition-Sys1 (2,2B activos); el tamaño del repo exportado es 12,7 GB |
| Parametros activos | 2,2B en Cognition-Sys1; en PerAction los expertos tienen multiplicadores FFN 4 / 6 / 2 (no se indica el total activo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b empaquetado en tiles (`bfp8-packed/`, 7,88 GB) y bfloat4_b (`bfp4-packed/`, 4,87 GB); resto de capas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (incluye LICENSE_Tencent_HY) |
| Formato de pesos | safetensors empaquetados en tiles para Tenstorrent Tensix; biblioteca transformers |

## Arquitectura y entrenamiento

El núcleo PerAction es un Mixture-of-Transformers con tres tipos de expertos (Percepción, Acción y Predicción) y multiplicadores FFN de 4, 6 y 2 respectivamente. Se entrena desde cero sobre el espacio `pose100`, una representación de estado-acción de 100 dimensiones para cuerpo completo compartida por todas las morfologías de pre-entrenamiento; la idea es que el modelo aprenda una interfaz común que después se recorta a la morfología del robot objetivo con `apexio-peraction checkpoint init` y se post-entrena con demostraciones LeRobot v3. La latencia de acción declarada para esta variante `m` es de 28,1 ms.

El bloque de cognición (Cognition-Sys1) es HY-Embodied-0.5, un VLM MoT de 4B totales y 2,2B activos, congelada su embedding de vocabulario y entrenado con tasa de aprendizaje 0,1x; se lee como 32 tokens registro insertados en la secuencia y sus tokens de objetivo se cachean fuera del bucle de control, de modo que no penalizan la latencia por paso. La cuantización de Xylolabs aplica redondeo exacto `bfloat8_b` de TT-NN en el caso de 8 bits y una búsqueda de exponente compartido por bloque (`EXP_OFFSETS=(0, -1)`) en el de 4 bits, con paridad en espacio de pesos frente al checkpoint BF16 sobre las 845 matrices empaquetadas: PCC mínimo 0,999961 y rel-L2 medio 0,00754 para bfp8; PCC mínimo 0,991417 y rel-L2 medio 0,11055 para bfp4. No se detallan en la información disponible el número de tokens de entrenamiento ni si se usó RLHF o DPO.

## Capacidades

- Generación de acciones motoras en el espacio `pose100` de 100 dimensiones para control de cuerpo completo.
- Percepción visual mediante el VLM HY-Embodied-0.5 integrado como Cognition-Sys1.
- Comprensión de instrucciones de objetivo en lenguaje natural, cacheadas fuera del bucle de control.
- Razonamiento multi-paso de tipo agente, con la cognición separada del bucle rápido de acción.
- Adaptación a morfologías distintas mediante recorte del cabeza de acción y post-entrenamiento con demostraciones LeRobot v3.
- Exportación nativa a hardware Tenstorrent Tensix en 8 y 4,5 bits por matriz lineal.
- No se documentan en la información disponible capacidades de tool calling, function calling, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Manipulación robótica de cuerpo completo: el modelo produce acciones de 100 dimensiones directamente desde observación visual e instrucción, lo que permite controlar brazos, manos y base con un único cabezal de acción tras el recorte a la morfología del robot.
- Robots con aceleradores Tenstorrent: al estar empaquetado en tiles bfp8 o bfp4, se puede ejecutar en Blackhole o Wormhole con el stack TT-NN, útil cuando no se quiere depender de GPU en el robot.
- Bucle de control de baja latencia: los 28,1 ms de latencia de acción del tier `m` lo sitúan en el rango de frecuencias de control de decenas de hercios, con los tokens de objetivo cacheados para no recalcular la cognición en cada paso.
- Investigación en IA corpórea y transferencia entre morfologías: al compartir espacio `pose100`, sirve de base para comparar estrategias de post-entrenamiento en robots con distintos grados de libertad.
- Punto de partida para post-entrenamiento en producción: el flujo `checkpoint init` más entrenamiento con LeRobot v3 permite adaptar el modelo a un robot concreto sin partir de cero.
- Prototipado en simulación y laboratorio: las versiones nano (0,47B, 7,8 ms) y s (1,46B, 17,5 ms) de la misma familia permiten iterar en banco antes de pasar al tier `m` en la máquina real.
- Despliegue en entornos con restricciones de memoria: la variante bfp4 de 4,87 GB reduce la huella frente a los 7,88 GB de bfp8, con un rel-L2 medio de 0,11055 que conviene validar en la tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos cuantitativos son de paridad de la cuantización en espacio de pesos:

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo | PCC medio | rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| bfp8-packed | 7,88 GB | 845 | 0,999961 | 0,999972 | 0,00754 |
| bfp4-packed | 4,87 GB | 845 | 0,991417 | 0,993868 | 0,11055 |

La latencia de acción declarada por el autor para el tier `m` es de 28,1 ms; no se indica en qué dispositivo se midió.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole y Wormhole son las marcas mencionadas por el autor de la cuantización).
- Huella en disco de los pesos exportados: 7,88 GB en bfp8-packed y 4,87 GB en bfp4-packed; 12,7 GB es el tamaño total del repositorio.
- Memoria del dispositivo: no disponible; la model card no indica un presupuesto concreto de SRAM o DRAM de Tensix para cargar el paquete.
- Despliegue: el paquete se descarga y se verifica o desempaqueta a BF16 con `python -m tensix_bfp.packed verify/unpack` de tensix-bfp-gptq; el modelo base usa la biblioteca transformers.
- Compatibilidad con GPU consumer: no disponible; esta exportación está pensada para Tensix y no se documenta su uso en GPU.
- Latencia y throughput: solo se declara la latencia de acción del modelo original (28,1 ms para el tier `m`); no hay mediciones publicadas sobre Tensix.
- Nota de despliegue: las capas que no son lineales empaquetadas (embeddings, MLPs de AdaLN, MLPs de visión de ancho 4304, proyecciones de E/S de acción, normas y sesgos) permanecen en BF16 y deben soportarse en el runtime.

## Comparativa con modelos similares

| Modelo | Tier | Parametros PerAction | Latencia de accion | Cognition-Sys1 | Contexto | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|---|
| Hy-Embodied-Apexio-1.0-m-hy05-Tenstorrent-Tensix | m | 3,26B | 28,1 ms | HY-Embodied-0.5 (4B / 2,2B activos) | no disponible | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Hy-Embodied-Apexio-1.0-s-hy05 | s | 1,46B | 17,5 ms | HY-Embodied-0.5 (entrenado) | no disponible | no disponible | Hugging Face (tencent) |
| Hy-Embodied-Apexio-1.0-nano-hy05 | nano | 0,47B | 7,8 ms | HY-Embodied-0.5 (entrenado) | no disponible | no disponible | Hugging Face (tencent) |
| Hy-Embodied-Apexio-1.0-s-rynn1.1 | s | 1,46B | 17,5 ms | RynnBrain1.1-2B (entrenado) | no disponible | no disponible | Hugging Face (tencent) |

Las variantes nano y s reducen parámetros y latencia a costa de menor capacidad; la versión `s-rynn1.1` sustituye el backbone de cognición por RynnBrain1.1-2B. La exportación Xylolabs se diferencia de todas ellas por el formato Tensix y la cuantización bfp8/bfp4, no por arquitectura.

## Limitaciones y advertencias

- Sesgos: no disponibles; la model card no documenta análisis de sesgos del modelo base ni de la cuantización.
- Alucinación: el bloque de cognición es un VLM y puede generar interpretaciones erróneas de la escena; el autor no aporta tasas de error en tareas reales.
- Idioma: la lista de idiomas no está disponible, por lo que no se puede garantizar el rendimiento en castellano ni en otras lenguas del soporte nativo de HY-Embodied-0.5.
- Licencia: Apache-2.0 permite uso comercial, pero se incluye LICENSE_Tencent_HY y conviene revisar las condiciones del modelo base de Tencent antes de desplegar.
- Cuantización: bfp4 mantiene un rel-L2 medio de 0,11055 frente al BF16, muy superior al 0,00754 de bfp8; la Paridad en espacio de pesos no garantiza equivalencia en la tarea de control, así que debe validarse en la morfología objetivo antes de producción.
- Exportación parcial: solo se empaquetan 845 matrices lineales; embeddings, MLPs de visión, proyecciones de acción, normas y sesgos siguen en BF16, con el coste de memoria asociado.
- Madurez: el repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; es un proyecto comunitario independiente no afiliado ni respaldado por Tenstorrent Inc.
- Post-entrenamiento obligatorio: el modelo es un pre-entrenamiento sobre `pose100`; usar el checkpoint sin recortar al cuerpo del robot y sin post-entrenar no es el flujo previsto.
- Contexto: la longitud de ventana no está publicada, lo que impide planificar cargas de instrucciones o historiales largos con garantías.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-Embodied-Apexio-1.0-m-hy05-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05
- Revisión base referenciada: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05/tree/fcc2cc0beb7593af8100bee8453c8540e92a8fc6
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper: https://arxiv.org/abs/2612.13810
- Código: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Colección de modelos: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Página del proyecto: https://tairos.tencent.com/openSourceModels/hy-embodied-apexio-1.0
- Versión nano: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-hy05
- Versión s: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-hy05
- Versión s con RynnBrain: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-rynn1.1
