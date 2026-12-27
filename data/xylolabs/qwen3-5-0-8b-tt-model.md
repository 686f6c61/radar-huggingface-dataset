# Xylolabs/Qwen3.5-0.8B-tt-model

## Resumen

Qwen3.5-0.8B-tt-model es un paquete de despliegue publicado por Xylolabs para ejecutar el modelo Qwen/Qwen3.5-0.8B como servicio de chat de solo texto (API compatible con OpenAI) sobre un único chip Tenstorrent Blackhole. No es un modelo nuevo ni un ajuste fino ligero: es un bundle de cuantización y configuración (etiquetas `bfp4`, `blackhole`, `p150`, `quietbox2`) que incluye pesos en formato `bfp4-packed` y el andamiaje necesario para servirlos con `tt-model-manager`.

El problema que resuelve es de ejecución en hardware específico: permite levantar un LLM de 0,8 B de parámetros en aceleradores Tenstorrent en lugar de en GPU NVIDIA/AMD, con un flujo de dos comandos (`tt-model pull ... --with-weights` y `tt-model serve ... --port 20000`). Es relevante en 2026 porque amplía el ecosistema de inferencia de bajo consumo más allá de CUDA: el stack se apoya en TT-NN 0.83.0 y SFPI 7.96.0, con kernels propios (`tensix-kernels`) y un runner propio (`tensix-runner`).

La arquitectura del modelo base no está documentada con detalle en la información disponible; se sabe que es un modelo de texto de la familia Qwen3.5 con 0,8 mil millones de parámetros (de ahí la denominación 0.8B) y licencia Apache-2.0. La longitud de contexto, los idiomas y los datos de entrenamiento no aparecen en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen/Qwen3.5-0.8B; solo texto) |
| Parametros totales | 0,8 mil millones (por el identificador del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp4 (Block Floating Point de 4 bits, formato `bfp4-packed`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (tanto el codigo del bundle como los pesos) |
| Formato de pesos | bfp4-packed (formato propietario del pipeline Tensix) |
| Hardware objetivo | Tenstorrent Blackhole (etiquetas p150 y quietbox2) |
| Pipeline | text-generation |
| Stream de datos | no disponible |

## Arquitectura y entrenamiento

El bundle no documenta la arquitectura interna de Qwen3.5-0.8B en la información disponible. Lo que sí describe es la capa de despliegue: los pesos se empaquetan en `bfp4-packed/` (carga referenciada al commit `458ad0746280` del repositorio `Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix`) y se ejecutan sobre TT-NN 0.83.0 con SFPI 7.96.0. La cuantización BFP4 reduce el ancho de bits a 4 manteniendo un exponente compartido por bloque, lo que encaja con la arquitectura Tensix de los chips Blackhole, que trabaja de forma nativa con formatos de bloque.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El bundle sí aporta detalles operativos: el servidor carga el tokenizador desde la misma revisión que el checkpoint y realiza un calentamiento antes de anunciar disponibilidad, y el changelog del 27 de diciembre de 2026 indica que los resultados de herramientas se devuelven en el formato propio del modelo, con errores claros para peticiones mal formadas y conservando las etiquetas de herramienta en las respuestas.

## Capacidades

- Generación de texto en formato de chat con API compatible con OpenAI.
- Servicio de solo texto: el bundle es explícitamente text-only, sin capacidades de visión.
- Soporte de peticiones con herramientas: el changelog menciona formato propio para resultados de herramientas y conservación de etiquetas de herramienta en las respuestas. El comando de comprobación `tt-model check --no-tools` sugiere que existe un modo con herramientas y un modo sin ellas.
- Ejecución local sobre un único chip Tenstorrent Blackhole (P150 o QuietBox 2).
- Cálculo aritmético básico demostrado en el propio quickstart del autor ("¿Cuánto es 17 * 24?"), sin datos de precisión publicados.
- Multilingüismo: no disponible; los idiomas del modelo no se declaran.
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat local en un Blackhole: el caso de uso principal documentado por el autor. Se levanta con `tt-model serve` en el puerto 20000 y se consume desde otro terminal, sin GPU ni CUDA en el entorno.
- Laboratorio de pruebas de inferencia en aceleradores Tenstorrent: útil para equipos que quieren validar el stack TT-NN y el runner de Xylolabs con un modelo pequeño antes de escalar a modelos mayores.
- Automatización dentro de un agente de programación: la propia model card propone pasar una instrucción a un agente (por ejemplo, "ejecuta esta URL en tt-model") para que aprovisione y sirva el modelo de forma autónoma; encaja en entornos CI con hardware Tenstorrent.
- Asistente de cálculo y consultas cortas de bajo consumo: un modelo de 0,8 B en BFP4 corre en un solo chip y sirve para preguntas aritméticas simples y respuestas rápidas, tal como muestra la comprobación `tt-model check`.
- Demostraciones de inferencia soberana o en redes cerradas: la cuantización a 4 bits y la dependencia exclusiva de un chip Tenstorrent permiten desplegar en infraestructura sin GPU y con licencia Apache-2.0 sin restricciones de redistribución.
- Evaluación de pipelines de herramientas: el changelog县公安局 evidencia soporte para resultados de herramientas en el formato del modelo, lo que permite construir un bucle de tool calling local para prototipos de agentes sin depender de un proveedor externo.
- Empaquetado y reproducibilidad de revisiones: el bundle referencia el tokenizador y los pesos a revisiones concretas (`458ad0746280`) y pinea commits de `tensix-runner` y `tensix-kernels` en `install.sh`, lo que lo convierte en un objeto útil para auditar despliegues reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único resultado observable en la model card es cualitativo: el servidor devuelve respuesta a "What is 17 * 24?" mediante `tt-model check`, sin cifras de precisión, latencia ni throughput.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta sobre un chip Tenstorrent Blackhole, no sobre memoria GDDR/HBM de GPU. No se especifica el tamaño de memoria on-chip requerido en la información disponible.
- GPU: no se soportan GPU en este bundle; el requisito es un chip Tenstorrent Blackhole (etiquetas `blackhole`, `p150`, `quietbox2`).
- Consumer GPU: no aplica; el formato `bfp4-packed` y el runner `tensix-runner` están orientados a Tensix/Blackhole.
- Plataforma de host: x86-64 Linux, según "Slowstart for humans".
- Software: TT-NN 0.83.0 y SFPI 7.96.0, instalados por `install.sh`; commits de `tensix-runner` y `tensix-kernels` pineados en ese mismo script.
- Despliegue: `tt-model-manager` (`tt-model pull`, `tt-model serve`, `tt-model check`), con puerto configurable (20000 en el ejemplo). El servidor anuncia disponibilidad tras el calentamiento.
- vLLM, llama.cpp, Ollama o TGI: no se mencionan como opciones de despliegue en la información disponible.
- Latencia y throughput: no disponible. El bundle indica que el servidor realiza un calentamiento antes de declarar readiness, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / ejecucion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-tt-model | 0,8 B | no disponible | bfp4-packed sobre Tensix/Blackhole | Apache-2.0 | Bundle de despliegue con tt-model-manager |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8 B | no disponible | Pesos originales (formato no indicado) | Apache-2.0 | Base de la ficha; sin empaquetar para Tensix |
| Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix | 0,8 B | no disponible | Repositorio de artefactos Tensix; fuente de `bfp4-packed/` | no disponible | Origen del directorio `bfp4-packed/` en commit `458ad0746280` |
| Otros modelos de tamaño 0,8 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación numérica de rendimiento no puede realizarse: no hay benchmarks publicados para ninguno de los elementos de la tabla en la información disponible. La diferenciación clave del bundle frente al modelo base es el pipeline de ejecución (BFP4 y Tensix) y la API OpenAI local, no la calidad del modelo.

## Limitaciones y advertencias

- Sesgos: no hay información sobre sesgos declarados en la model card.
- Alucinación: un modelo de 0,8 B tiene una capacidad de razonamiento limitada; no hay datos de evaluación que acoten su tasa de error. La única comprobación publicada es una multiplicación simple.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no están disponibles, por lo que no se debe asumir ventana larga ni multilingüismo en producción.
- Formato propietario: los pesos en `bfp4-packed` no son portables a vLLM, llama.cpp ni Ollama según la información disponible; el despliegue queda atado al stack TT-NN 0.83.0, SFPI 7.96.0 y `tt-model-manager`.
- Dependencia de commits concretos: el runner y los kernels se fijan a commits en `install.sh`; actualizar esos componentes puede romper la compatibilidad del bundle.
- Licencia: el código del bundle y los pesos son Apache-2.0, lo que permite uso comercial y redistribución con las obligaciones de atribución de la licencia.
- Marcas registradas: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Adopción: el modelo registra 0 descargas y 0 likes en el momento de la captura, por lo que no hay evidencia de uso en producción ni de validación por terceros.
- Respuestas con etiquetas de herramienta: el changelog indica que el servidor conserva las etiquetas de herramienta en las respuestas; los consumidores deben estar preparados para ese formato.

## Enlaces

- [Xylolabs/Qwen3.5-0.8B-tt-model en Hugging Face](https://huggingface.co/Xylolabs/Qwen3.5-0.8B-tt-model)
- [Modelo base Qwen/Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B)
- [Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix (directorio bfp4-packed en el commit 458ad0746280)](https://huggingface.co/Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix/tree/458ad0746280eca0183922c0b2a88dca1f3a39e1/bfp4-packed)
- [tt-model-manager (Tenstorrent)](https://github.com/tenstorrent/tt-model-manager)
- [tensix-runner (XylolabsInc)](https://github.com/XylolabsInc/tensix-runner)
- [tensix-kernels (XylolabsInc)](https://github.com/XylolabsInc/tensix-kernels)
- [tensix-bfp-gptq (assets de marca)](https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg)
