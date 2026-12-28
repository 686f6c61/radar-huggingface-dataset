# Xylolabs/Hy-Embodied-Apexio-1.0-m-hy05-Tenstorrent-Tensix

## Resumen

Hy-Embodied-Apexio-1.0-m-hy05-Tenstorrent-Tensix es la exportación cuantizada en formato tile-packed de Tenstorrent Tensix (`bfloat8_b` y `bfloat4_b`) del checkpoint `tencent/Hy-Embodied-Apexio-1.0-m-hy05`, un modelo de robótica y visión-lenguaje-acción (VLA) del tier `m` de la familia Hy-Embodied-Apexio-1.0 desarrollada por Tencent Robotics X junto con Futian Laboratory y Tencent Hy Team. La conversión la publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

El modelo combina un núcleo PerAction de tipo Mixture-of-Transformers de 3,26B parámetros (ancho 1664, profundidad 28, 26 cabezas, expertos Perception/Action/Prediction con multiplicadores FFN 4/6/2) con un backbone de cognición HY-Embodied-0.5 (MoT VLM de 4B totales y 2,2B activos), que se lee como 32 tokens de registro en secuencia. Se entrenó desde cero sobre el espacio de estado-acción de cuerpo completo `pose100` de 100 dimensiones y está pensado como punto de partida para post-entrenamiento sobre un robot concreto tras recortar el checkpoint al cuerpo objetivo.

La relevancia de esta variante concreta es la cuantización para aceleradores Tensix: incluye 845 matrices lineales empaquetadas en bloques, con solo 7,88 GB en BFP8 y 4,87 GB en BFP4 (frente a 12,7 GB del repositorio completo), manteniendo una paridad de pesos muy alta en BFP8 (PCC mínimo de 0,999961) y razonable en BFP4 (PCC mínimo 0,991417). Las licencias Apache-2.0 del original y de la conversión permiten uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (PerAction: Perception/Action/Prediction) + HY-Embodied-0.5 MoT VLM como Cognition-Sys1 |
| Parametros totales | 3,26 B en el núcleo PerAction; 4 B totales del backbone de cognición (2,2 B activos) |
| Parametros activos | 2,2 B en el backbone HY-Embodied-0.5 (MoE/MoT); núcleo PerAction denso |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Tensor-based block-float BFP8 (`bfloat8_b`) y BFP4 (`bfloat4_b`, 4,5 bits), tile-packed; pesos lineales empaquetados en bloques, resto en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (`LICENSE` y `LICENSE_Tencent_HY`) |
| Formato de pesos | safetensors tile-packed para Tensix (`bfp8-packed/`, `bfp4-packed/`), descomprimibles a BF16 |

## Arquitectura y entrenamiento

El núcleo PerAction es un Mixture-of-Transformers con ancho 1664 y profundidad 28 (26 cabezas de atención), dividido en tres expertos funcionales con multiplicadores FFN distintos: Perception (4x), Action (6x) y Prediction (2x), que suman 3,26B parámetros. La parte de cognición, HY-Embodied-0.5, es un modelo MoT visión-lenguaje de 4B totales y 2,2B activos cuyos tokens de objetivo se cachean fuera del bucle de control y que se incorpora al núcleo como 32 tokens de registro dentro de la secuencia. Durante su entrenamiento se congeló el embedding del vocabulario y se aplicó un learning rate de 0,1x.

El entrenamiento es desde cero sobre el espacio de estado-acción `pose100` de 100 dimensiones compartido por todas las encarnaciones de pre-entrenamiento, lo que permite posteriores flujos de post-entrenamiento por robot. La conversión de Xylolabs aplica rounding tipo TT-NN `bfloat8_b` en BFP8 y una búsqueda de exponente compartido por bloque (`EXP_OFFSETS=(0, -1)`) en BFP4, sobre 845 matrices lineales; las embeddings, los MLPs AdaLN/time, los MLPs de visión de 4304 de ancho, las proyecciones de E/S de acción, las normas y los sesgos permanecen en BF16. No consta en la información disponible qué mecanismo de alineación (RLHF/DPO) se usó, ni el volumen de tokens de entrenamiento o la composición del dataset.

## Capacidades

- Control robótico visión-lenguaje-acción (VLA) en espacio de acción `pose100` de 100 dimensiones (estado-acción para cuerpo completo).
- Generación de acciones de baja latencia (28,1 ms por paso de acción en el tier `m` según la tabla de la familia).
- Comprensión de objetivos expresados en lenguaje natural mediante el backbone VLM HY-Embodied-0.5.
- Separación entre planificación de cognición (tokens de objetivo cacheados fuera del bucle de control) y ejecución de acciones en el bucle de control.
- Mineros expertos especializados (Perception/Action/Prediction) dentro de un único Mixture-of-Transformers.
- Capacidad de inicialización y recorte por robot mediante `apexio-peraction checkpoint init`.
- Soporte de post-entrenamiento a partir de demostraciones en formato LeRobot v3.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Control de robots de cuerpo completo: el modelo mapea observaciones y objetivos de lenguaje a acciones en el espacio `pose100` de 100 dimensiones, lo que permite pilotar humanoides o brazos articulados tras recortar el checkpoint al cuerpo objetivo con `apexio-peraction checkpoint init`.
- Investigación en VLA embodied: como base pre-entrenada, sirve para estudiar el efecto del post-entrenamiento sobre demostraciones LeRobot v3 sin partir de un modelo entrenado para un único robot.
- Evaluación en hardware Tensix: las carpetas `bfp8-packed/` (7,88 GB) y `bfp4-packed/` (4,87 GB) están diseñadas para cargarse directamente en aceleradores Tenstorrent (Blackhole/Wormhole), útil para benchmarkear latencia y paridad numérica en silicio.
- Generación de acciones en tiempo real: la latencia de 28,1 ms de un paso de acción del tier `m` —en el setup de referencia del autor— posibilita bucles de control a decenas de Hz si se combina con el cacheo de tokens de objetivo fuera del bucle.
- Punto de partida para un modelo de manipulación específico: a partir del checkpoint se puede continuar el entrenamiento con unas pocas horas de teleoperación de un brazo para obtener un controlador de manipulación con comprensión de instrucciones.
- Compresión de despliegue en robótica embebida: la variante BFP4 (4,87 GB) permite colocar el núcleo en placas embebidas con memoria limitada sacrificando un mínimo de precisión en pesos (PCC mínimo 0,991417).
- Pipeline de verificación numérica: el repositorio incluye `quant_report.json`, `MANIFEST` y `BENCHMARKS.md`, que permiten auditar la degradación de cada subsistema antes de desplegar en producción.

## Benchmarks y rendimiento

Los benchmarks de paridad de pesos que publica el autor (medidos en CPU con PyTorch 2.15.0 frente al checkpoint BF16 sobre las 845 matrices empaquetadas):

| Carpeta | Tamano | Matrices empaquetadas | Min weight PCC | Mean weight PCC | Mean rel-L2 |
|---|---:|---:|---:|---:|---:|
| Xylolabs BFP8 (`bfp8-packed/`) | 7,88 GB | 845 | 0,999961 | 0,999972 | 0,00754 |
| Xylolabs BFP4 (`bfp4-packed/`) | 4,87 GB | 845 | 0,991417 | 0,993868 | 0,11055 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K o métricas de éxito robótico) en la información disponible. La latencia de 28,1 ms por paso de acción aparece en la tabla de la familia como dato del tier `m`, pero no se acompaña de hardware de referencia ni de configuración en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria de inferencia: 7,88 GB para `bfp8-packed/`, 4,87 GB para `bfp4-packed/`, y 12,7 GB si se descomprime a BF16 (tamaño del repositorio).
- GPU recomendadas: una RTX 4090 (24 GB) o superior puede albergar la versión BFP8/BFP4 descomprimida a BF16; las tarjetas de 16 GB también son suficientes en BF16 para el núcleo. Los aceleradores Tenstorrent (Blackhole/Wormhole) son el destino nativo de las carpetas tile-packed.
- Cabe en GPU de consumo: sí, tanto en BFP4 como en BFP8 descomprimidas, en RTX 4090, RTX 4080 y similares con 16 GB o más.
- Opciones de despliegue: herramientas `tensix-bfp-gptq` (`python -m tensix_bfp.packed verify` / `unpack`) para verificar y descomprimir; el modelo base usa `transformers`. Para servir en GPU estándar (vLLM, llama.cpp, Ollama, TGI) no hay constancia en la información disponible.
- Latencia y throughput: 28,1 ms de latencia de acción para el tier `m` (dato de la familia, hardware no especificado). No se dispone de throughput de tokens ni de acciones por segundo para las variantes cuantizadas.

## Comparativa con modelos similares

| Modelo | Nucleo | Backbone de cognicion | Latencia de accion | Licencia | Disponible en |
|---|---|---:|---:|---|---|
| Hy-Embodied-Apexio-1.0-nano-hy05 | 0,47 B | HY-Embodied-0.5 | 7,8 ms | Apache-2.0 | Hugging Face |
| Hy-Embodied-Apexio-1.0-s-hy05 | 1,46 B | HY-Embodied-0.5 | 17,5 ms | Apache-2.0 | Hugging Face |
| Hy-Embodied-Apexio-1.0-m-hy05 | 3,26 B | HY-Embodied-0.5 | 28,1 ms | Apache-2.0 | Hugging Face |
| Hy-Embodied-Apexio-1.0-s-rynn1.1 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Dentro de la familia, la variante `m-hy05` duplica aproximadamente la latencia del tier `s` pero con un núcleo de 3,26B, lo que suele asociarse a mayor capacidad de generalización; el tier `nano` es la opción de ultra baja latencia para placas embebidas. Los datos de `s-rynn1.1` están incompletos en la información disponible, por lo que no se puede hacer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- No es un modelo listo para usar en un robot: es un checkpoint pre-entrenado que requiere recorte al cuerpo objetivo y post-entrenamiento con demostraciones LeRobot v3.
- La latencia de referencia (28,1 ms) probablemente corresponde a hardware de Tencenter/Tenstorrent y no es trasladable a GPU de consumo; conviene medirla antes de fijar la frecuencia de control.
- BFP4 introduce una degradación notable: rel-L2 media de 0,11055 frente a 0,00754 en BFP8, aunque el PCC mínimo supera 0,991; en tareas que requieran precisión de acciones o contacto físico, validar el impacto.
- La cuantización solo se aplica a 845 matrices lineales; capas como MLPs de visión de 4304 de ancho, AdaLN/time MLPs, proyecciones de acción y normas permanecen en BF16, lo que limita el ahorro de memoria agregado.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe del VLM.
- Sesgos conocidos y riesgo de alucinación no documentados en la información disponible.
- Aviso de marca: la conversión es un proyecto comunitario de Xylolabs no afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Aunque la licencia es Apache-2.0, `LICENSE_Tencent_HY` puede añadir avisos aplicables además de los términos de la licencia principal; revisar ambos antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-Embodied-Apexio-1.0-m-hy05-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05
- Revision base: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05/tree/fcc2cc0beb7593af8100bee8453c8540e92a8fc6
- Herramienta de cuantizacion/verificacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/hy-embodied-apexio-1.0-m-hy05-tenstorrent-tensix/
- Paper: https://arxiv.org/abs/2612.13810
- Codigo de la familia: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Coleccion en Hugging Face: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Pagina de proyecto: https://tairos.tencent.com/openSourceModels/hy-embodied-apexio-1.0
- Informe de cuantizacion (referenciado en la model card): `BENCHMARKS.md`, `quant_report.json`, `MANIFEST` en el propio repositorio
