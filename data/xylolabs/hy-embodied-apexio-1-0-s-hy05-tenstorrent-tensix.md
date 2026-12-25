# Xylolabs/Hy-Embodied-Apexio-1.0-s-hy05-Tenstorrent-Tensix

## Resumen

Hy-Embodied-Apexio-1.0-s-hy05-Tenstorrent-Tensix es una exportación cuantizada en formatos nativos de Tenstorrent Tensix (`bfloat8_b` y `bfloat4_b`) del checkpoint `tencent/Hy-Embodied-Apexio-1.0-s-hy05`, un modelo de visión-lenguaje-acción (VLA) para robótica y IA encarnada. El modelo original lo desarrollan Tencent Robotics X, Futian Laboratory y Tencent Hy Team, y esta versión la publica Xylolabs como proyecto comunitario independiente, sin afiliación con Tenstorrent Inc.

El checkpoint base pertenece al tier `s` de la familia Hy-Apexio y combina un núcleo PerAction de mezcla de transformers (1,46B parámetros) con un backbone de cognición HY-Embodied-0.5 (VLM MoT de 4B parámetros totales y 2,2B activos). Está preentrenado sobre el espacio estado-acción `pose100` de 100 dimensiones para todo el cuerpo, y sirve como punto de partida para post-entrenamiento en un robot concreto mediante la herramienta `apexio-peraction checkpoint init` del proyecto.

Esta exportación es relevante porque permite ejecutar el modelo sobre aceleradores Tenstorrent (Tensix, Blackhole, Wormhole) empaquetando 845 matrices lineales en tiles con exponente compartido, con tamaños de repositorio de 9,7 GB totales y dos variantes (5,91 GB en bfp8 y 3,77 GB en bfp4), manteniendo una fidelidad de pesos muy alta frente al checkpoint BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT): núcleo PerAction (ancho 1024 x profundidad 28, 16 cabezas, expertos Perception/Action/Prediction con multiplicadores FFN 4/6/2) + Cognition-Sys1 HY-Embodied-0.5 VLM MoT |
| Parametros totales | No disponible de forma explícita para la familia; el núcleo PerAction tiene 1,46B y el backbone HY-Embodied-0.5 suma 4B (2,2B activos) |
| Parametros activos | 2,2B en el backbone VLM MoT; no se detalla el número activo del núcleo PerAction |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Tile-packed `bfloat8_b` (BF8/bfp8) y `bfloat4_b` (4,5 bits/bfp4) con exponente compartido por bloque; embeddings, AdaLN/time MLPs, MLPs de visión de ancho 4304, proyecciones de E/S de acción, normas y sesgos permanecen en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con `LICENSE_Tencent_HY`) |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp8-packed/` y `bfp4-packed/`), descomprimibles a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de transformers (Mixture-of-Transformers) con un núcleo PerAction de 28 capas y anchura 1024, 16 cabezas de atención y tres tipos de expertos (Perception, Action y Prediction) con distintos ensanchamientos FFN (4x, 6x y 2x respectivamente). Sobre ese núcleo se acopla el backbone de cognición HY-Embodied-0.5, un VLM MoT de 4B parámetros totales y 2,2B activos que se lee como 32 tokens de registro dentro de la secuencia; sus tokens de objetivo se cachean fuera del bucle de control para reducir latencia. El preentrenamiento se hizo desde cero sobre el espacio `pose100` (100 dimensiones de pose y acción de cuerpo completo), compartido por todas las encarnaciones de preentrenamiento. En el backbone de cognición se congeló el embedding del vocabulario y se entrenó a 0,1x de tasa de aprendizaje.

La innovación práctica de esta exportación es el empaquetado en tiles con exponente compartido por bloque al estilo de Tenstorrent: `bfp8-packed` aplica el redondeo exacto `bfloat8_b` de TT-NN y `bfp4-packed` usa una búsqueda de exponente compartido con `EXP_OFFSETS=(0, -1)`. La verificación de paridad en espacio de pesos, medida en CPU con PyTorch 2.15.0 frente al checkpoint BF16 sobre las 845 matrices empaquetadas, da una correlación PCC mínima de 0,999960 (media 0,999972) y un error rel-L2 medio de 0,00750 para bfp8, y PCC mínimo de 0,991532 (media 0,993915) con rel-L2 medio de 0,11010 para bfp4. No se detallan en la ficha disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Modelo de visión-lenguaje-acción (VLA) para robótica y IA encarnada: percibe escenas visuales, comprende objetivos y produce acciones.
- Núcleo PerAction entrenado sobre espacio de estado-acción `pose100` de 100 dimensiones de cuerpo completo.
- Expertos especializados Perception, Action y Prediction dentro de un mismo MoT.
- Backbone de cognición HY-Embodied-0.5 que aporta razonamiento visual-lenguaje y se lee como 32 tokens de registro.
- Punto de partida para post-entrenamiento en robots concretos con demos en formato LeRobot v3.
- Compatible con `endpoints_compatible` y la librería `transformers` (pipeline `robotics`).
- No se documentan capacidades explícitas de tool calling, agentes multi-paso, visión generalista ni modo de razonamiento en esta ficha.

## Casos de uso

- Manipulación robótica en brazo de laboratorio: inicializar el checkpoint con `apexio-peraction checkpoint init` para adaptar el espacio `pose100` a la morfología del brazo y post-entrenar con las demostraciones LeRobot v3 del robot; el núcleo PerAction de 1,46B ofrece 17,5 ms de latencia por acción en BF16, adecuado para control en bucle cerrado.
- Robots móviles con base bípeda: reutilizar el espacio de pose-toda-la-pose de 100 dimensiones y afinar el PerAction con demos proactivas; el cacheo de tokens de objetivo fuera del bucle de control reduce el costo por paso.
- Investigación en VLA: usar este checkpoint como baseline reproducible para comparar arquitecturas de mezcla de expertos (Perception/Action/Prediction) sobre el mismo corpus.
- Evaluación de cuantización en aceleradores Tenstorrent: ejecutar `bfp8-packed` o `bfp4-packed` en tarjetas Blackhole/Wormhole y medir el impacto real de la precisión (PCC 0,99996 y 0,99153 respectivamente) sobre la tasa de éxito de manipulación.
- Integración en cadenas de aprendizaje por imitación: servir el modelo como actor principal en pipelines de imitación con LeRobot v3 y evaluar la conveniencia de partir del checkpoint `s` frente al `nano` (0,47B, 7,8 ms) o el `m` (3,26B, 28,1 ms).
- Prototipado de agentes encarnados interactivos: el lema del proyecto ("Always-On Perceptual Embodied X-agent for Interactive Operations") indica uso en operaciones interactivas continuas donde el modelo percibe, planifica y actúa en bucle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La información de la model card solo reporta métricas de paridad de pesos entre la exportación empaquetada y el checkpoint BF16 original:

| Variante | Tamaño | Matrices empaquetadas | PCC mínimo | PCC medio | rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 5,91 GB | 845 | 0,999960 | 0,999972 | 0,00750 |
| `bfp4-packed/` | 3,77 GB | 845 | 0,991532 | 0,993915 | 0,11010 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como orientación, el repositorio pesa 9,7 GB y las variantes empaquetadas pesan 5,91 GB (bfp8) y 3,77 GB (bfp4); el núcleo PerAction (1,46B en BF16, ~2,9 GB) es el principal consumidor en el bucle de control.
- GPU recomendadas: no disponibles; el formato objetivo son aceleradores Tenstorrent Tensix (Blackhole/Wormhole) y no se documenta soporte para A100, H100 o RTX 4090 en esta ficha.
- Compatibilidad con GPU de consumo: no documentada; el formato `packed` no es cargable directamente por llama.cpp ni Ollama en esta ficha, aunque la herramienta `tensix-bfp-gptq` permite descomprimir a BF16 (tamaño completo) que sí puede ejecutarse en GPU con `transformers`.
- Opciones de despliegue: `transformers` (pipeline `robotics` y `endpoints_compatible`) tras descomprimir a BF16; el módulo `tensix_bfp.packed` (verify/unpack) de `tensix-bfp-gptq` para validar y descomprimir; no se indican recetas para vLLM, TGI ni llama.cpp.
- Latencia documentada por el proyecto: 17,5 ms por acción del núcleo PerAction en el tier `s` (7,8 ms en `nano`, 28,1 ms en `m`); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tier | Backbone cognitivo | Params PerAction | Latencia por acción | Formato | Licencia |
|---|---|---|---:|---:|---|---|
| Hy-Embodied-Apexio-1.0-nano-hy05 | nano | HY-Embodied-0.5 (entrenado) | 0,47B | 7,8 ms | BF16 original | Apache-2.0 |
| **Hy-Embodied-Apexio-1.0-s-hy05** (este) | s | HY-Embodied-0.5 (entrenado) | 1,46B | 17,5 ms | BF16 original / bfp8 / bfp4 Tensix | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-hy05 | m | HY-Embodied-0.5 (entrenado) | 3,26B | 28,1 ms | BF16 original | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-rynn1.1 | s | RynnBrain1.1-2B (entrenado) | 1,46B | no disponible | BF16 original | no disponible |

Comparado con los otros tiers, `s-hy05` equilibra el tamaño (1,46B frente a 0,47B y 3,26B) con una latencia intermedia (17,5 ms frente a 7,8 y 28,1 ms). La variante Tenstorrent que documenta esta ficha es la única con empaquetado nativo `bfloat8_b`/`bfloat4_b` para aceleradores Tensix. No se dispone de comparaciones con VLA de otros fabricantes en la información disponible.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento, no un modelo listo para producción en un robot concreto; requiere recorte de morfología y post-entrenamiento con demos propias.
- La variante `bfp4-packed` reduce el tamaño un 36 % respecto a bfp8 pero introduce un error rel-L2 medio del 11,0 % en espacio de pesos; puede degradar la precisión de manipulación fina y no se mide aún en benchmarks de tarea.
- No se documentan sesgos conocidos ni tasas de alucinación para este modelo.
- El idioma y la cobertura multilingüe no están disponibles en la ficha.
- El modelo está pensado para el espacio de pose `pose100` de 100 dimensiones; los robots con morfologías fuera de ese espacio pueden requerir adaptaciones.
- La licencia Apache-2.0 incluye `LICENSE_Tencent_HY`; conviene revisar condiciones específicas de Tencent antes de uso comercial.
- La cuantización en formato Tensix no es directamente ejecutable en las librerías convencionales (transformers, vLLM, llama.cpp) sin descomprimir antes a BF16 mediante `tensix-bfp-gptq`.
- Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.; este repositorio es una iniciativa comunitaria sin relación oficial con la compañía.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Hy-Embodied-Apexio-1.0-s-hy05-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-hy05/tree/a28ec850090daae34ac50d8aa1320b5029530bd9
- Herramienta de empaquetado y descomprimido: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe de cuantización: BENCHMARKS.md, quant_report.json y MANIFEST (referenciados en la model card del repositorio)
- Articulo tecnico: https://arxiv.org/abs/2612.13810
- Repositorio de codigo oficial: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Coleccion de modelos: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Pagina del proyecto: https://tairos.tencent.com/openSourceModels/hy-embodied-apexio-1.0
- Modelos hermanos: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-hy05 , https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05 , https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-rynn1.1
