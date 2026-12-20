# Xylolabs/Qwen3-4B-tt-model

## Resumen

Qwen3-4B-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que empaqueta el modelo base Qwen/Qwen3-4B en un formato optimizado para hardware Tenstorrent Blackhole (chip P150). No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint oficial de Qwen3-4B a un formato cuantizado bfp8 (block floating point de 8 bits) con kernels específicos para la arquitectura Tensix de Tenstorrent, gestionado mediante la herramienta tt-model-manager.

El paquete resuelve un problema concreto de infraestructura: ejecutar un LLM de 4.000 millones de parámetros sobre aceleradores Tenstorrent en lugar de GPUs convencionales, con un flujo de trabajo reproducible (tt-model pull, tt-model serve) y un servidor compatible con la API /v1/chat/completions de estilo OpenAI. Su relevancia radica en que amplía el ecosistema de inferencia más allá de NVIDIA y AMD, ofreciendo una alternativa de hardware open source con soporte de primera clase para modelos Qwen3.

La ficha se centra en las características del bundle y del modelo base subyacente; los datos específicos de entrenamiento de Qwen3-4B no se detallan en la información proporcionada y se marcan como no disponibles cuando corresponde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-4B); empaquetado para Tenstorrent Tensix/Blackhole |
| Parámetros totales | 4.000 millones (heredados de Qwen/Qwen3-4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | bfp8 (block floating point de 8 bits, formato bfp8-packed) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 (código del bundle y pesos) |
| Formato de pesos | bfp8-packed (checkpoint específico para Tenstorrent); no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El bundle no define una arquitectura propia: sirve el checkpoint Qwen/Qwen3-4B, un transformer decoder-only de 4.000 millones de parámetros desarrollado por Alibaba Qwen. La conversión realizada por Xylolabs transforma los pesos originales a un formato bfp8-packed, un esquema de punto flotante en bloque de 8 bits diseñado para aprovechar las unidades de cómputo Tensix del chip Blackhole. El paquete incluye kernels compilados (tensix-kernels) y un runner (tensix-runner) que ejecutan las operaciones del transformer sobre la malla Tensix.

El despliegue se realiza sobre x86-64 Linux con un chip Blackhole y requiere TT-NN 0.83.0 y SFPI 7.96.0, que el script install.sh configura automáticamente. El servidor expone /v1/chat/completions, procesa una generación cada vez y reutiliza una caché de kernels en disco entre ejecuciones para reducir el tiempo de arranque. No se proporcionan en la información disponible datos sobre el dataset de entrenamiento, el número de tokens, ni si Qwen3-4B utilizó RLHF o DPO; esos detalles pertenecen a la model card del modelo base y no se reproducen aquí.

## Capacidades

- Generación de texto en inglés y otros idiomas (heredadas de Qwen3-4B; la lista concreta de idiomas no está disponible en la información proporcionada).
- Razonamiento y matemáticas básicas: el propio quickstart del bundle incluye una comprobación con la pregunta "What is 17 * 24?".
- Conversación multi-turno mediante mensajes de sistema y usuario en /v1/chat/completions.
- Modo de razonamiento (thinking) heredado de la familia Qwen3, con etiquetas think en las respuestas cuando el modelo base las emite.
- Generación de código y soporte de tool calling: el bundle incluye una opción --no-tools en tt-model check, lo que indica que el servidor puede gestionar herramientas, aunque no se detallan los detalles de implementación.
- Ejecución en un único chip Blackhole (single-chip bundle), sin necesidad de clúster multi-chip.
- Servidor HTTP compatible con la API de chat completions de estilo OpenAI.

## Casos de uso

- Inferencia local sobre hardware Tenstorrent: equipos con un chip Blackhole P150 pueden ejecutar Qwen3-4B sin GPU NVIDIA, usando tt-model pull y tt-model serve para levantar un endpoint compatible con OpenAI en el puerto 20000.
- Prototipado de aplicaciones de chat: el endpoint /v1/chat/completions permite conectar clientes existentes (SDK de OpenAI, LangChain, etc.) cambiando únicamente la URL base, lo que facilita migrar prototipos a hardware Tenstorrent.
- Evaluación comparativa de rendimiento entre aceleradores: al ser un bundle reproducible con versiones fijadas de TT-NN y SFPI, sirve para medir latencia y throughput de Qwen3-4B en Blackhole frente a GPUs consumer o de datacenter.
- Asistentes de código en entornos aislados: la cuantización bfp8 reduce la huella de memoria y permite desplegar un modelo de 4.000 millones de parámetros en un único chip, adecuado para entornos con requisitos de soberanía de hardware o sin acceso a GPUs.
- Educación e investigación en arquitecturas de aceleradores: el bundle expone el flujo completo (checkpoint bfp8, kernels Tensix, runner y servidor), útil para estudiar cómo se mapea un transformer sobre una malla Tensix.
- Servicio de generación de texto de un solo flujo: el servidor procesa una generación cada vez, por lo que encaja en aplicaciones de baja concurrencia donde la simplicidad operativa prima sobre el throughput agregado.
- Pruebas de integración continua de kernels: la caché de kernels en disco y la comprobación tt-model check --no-tools permiten validar el correcto funcionamiento del bundle tras actualizaciones de TT-NN o SFPI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: chip Tenstorrent Blackhole (P150) sobre host x86-64 Linux; el bundle es de un solo chip.
- VRAM estimada: no aplica en el sentido convencional; los pesos se almacenan en bfp8-packed y se ejecutan en la memoria del chip Blackhole. No se indica el consumo exacto de memoria del dispositivo en la información proporcionada.
- GPU recomendadas: no aplica; este bundle no está pensado para GPUs NVIDIA o AMD, sino para aceleradores Tenstorrent.
- Cabe en GPU consumer: no, el formato bfp8-packed y los kernels Tensix son específicos de Tenstorrent.
- Software requerido: TT-NN 0.83.0, SFPI 7.96.0 y tt-model-manager (tt-model), instalables mediante install.sh.
- Opciones de despliegue: tt-model pull para descargar el bundle con pesos (--with-weights), tt-model serve --port 20000 para levantar el servidor, y tt-model check para validación rápida.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el servidor procesa una generación cada vez, lo que sugiere un diseño orientado a baja concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-tt-model | 4.000 M | No disponible | bfp8-packed para Tenstorrent Blackhole | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-4B | 4.000 M | No disponible en la información proporcionada | safetensors para GPU/CPU | Apache-2.0 | Hugging Face (modelo base oficial) |
| Xylolabs/Qwen3-4B-Tenstorrent-Tensix | 4.000 M | No disponible | Checkpoint bfp8-packed fuente del bundle | Apache-2.0 | Hugging Face (repositorio de origen del checkpoint) |

La comparativa se limita a variantes del mismo modelo base, ya que la información disponible no incluye datos de rendimiento que permitan contrastar con otros modelos de 4.000 millones de parámetros.

## Limitaciones y advertencias

- El bundle está ligado a hardware Tenstorrent Blackhole; no es portable a GPUs NVIDIA, AMD ni CPU sin una conversión adicional.
- El servidor procesa una generación cada vez, por lo que no es adecuado para cargas de alta concurrencia sin escalado horizontal.
- La cuantización bfp8 puede introducir degradaciones de calidad frente al checkpoint original en fp16/bf16; no se han publicado evaluaciones comparativas en la información disponible.
- Los sesgos y el riesgo de alucinación son los heredados de Qwen3-4B; no se documentan análisis específicos para esta conversión.
- La lista de idiomas soportados no está disponible en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El bundle fija versiones concretas de TT-NN (0.83.0) y SFPI (7.96.0); actualizaciones del stack pueden requerir recompilar kernels o regenerar la caché.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Qwen3-4B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Checkpoint fuente bfp8-packed: https://huggingface.co/Xylolabs/Qwen3-4B-Tenstorrent-Tensix/tree/021c5b8b357854f29c16801de88cc08b7dcb3f25/bfp8-packed
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- tensix-runner (Xylolabs): https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels (Xylolabs): https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- Repositorio tensix-bfp-gptq (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
