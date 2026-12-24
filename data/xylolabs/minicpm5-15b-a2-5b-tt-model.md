# Xylolabs/MiniCPM5-15B-A2.5B-tt-model

## Resumen

MiniCPM5-15B-A2.5B-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que empaqueta el modelo base openbmb/MiniCPM5-15B-A2.5B en formato bfp8 para ejecutarse en un único chip Tenstorrent Blackhole mediante el servidor de chat tensix-runner. No es un modelo entrenado desde cero: es una conversión y adaptación del checkpoint original de OpenBMB a una ruta de ejecución específica para aceleradores Tenstorrent, con todo lo necesario para levantar un endpoint de generación de texto en un solo dispositivo.

El modelo subyacente es un Mixture of Experts (MoE) de 15B de parámetros totales con 2,5B activos por token, lo que reduce de forma drástica el coste computacional por token frente a un modelo denso del mismo tamaño. La licencia es Apache-2.0 tanto para el código del bundle como para los pesos, lo que facilita el uso comercial y la integración en productos propios sin restricciones adicionales.

Su relevancia ahora es práctica: permite desplegar un modelo MoE de 15B en hardware Tenstorrent Blackhole (P150, QuietBox 2) con una instalación reproducible vía tt-model. La ficha de Hugging Face no incluye todavía resultados de benchmarks ni detalles de entrenamiento, por lo que la evaluación de calidad debe remitirse al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), derivada de openbmb/MiniCPM5-15B-A2.5B |
| Parametros totales | 15B (según el nombre del modelo base) |
| Parametros activos | 2,5B (según el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp8 (export bfp8/ en Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (código del bundle y pesos) |
| Formato de pesos | Bundle propio de tt-model / tensix-runner (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 15B de parámetros totales y 2,5B activos, según la nomenclatura del checkpoint openbmb/MiniCPM5-15B-A2.5B. La model card de este bundle no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; toda esa información corresponde a la model card del modelo base.

El bundle de Xylolabs contiene la adaptación de ejecución: pesos exportados en bfp8 (formato de punto flotante de bloques propio de Tenstorrent), kernels de inferencia en tensix-kernels, el runner tensix-runner, y scripts de instalación que fijan TT-NN 0.83.0 y SFPI 7.96.0. Las capas de expertos enrutadas se cargan al arrancar el servidor, y el launcher levanta un endpoint HTTP en el puerto indicado (20000 en el ejemplo de la documentación). No se documentan innovaciones como decodificación especulativa o atención linear para este bundle.

## Capacidades

- Generación de texto en modo chat, expuesto como servidor HTTP en un solo chip.
- Procesamiento de razonamiento aritmético básico: la propia documentación propone como verificación la pregunta "What is 17 * 24?".
- Arquitectura MoE con expertos enrutados, lo que reduce el cómputo por token al activar 2,5B de los 15B parámetros.
- Ejecución de inferencia en Tenstorrent Blackhole, sin depender de GPU NVIDIA.
- Instalación y gestión mediante tt-model (`pull` con `--with-weights`, `serve`, `check`).
- Endpoint de salud `/health` para comprobar disponibilidad antes de enviar la primera petición.
- Tool calling, visión, audio, multilingüismo o modo thinking: no disponibles en la información proporcionada para este bundle (y no documentados en la model card).

## Casos de uso

- Despliegue on-premise en aceleradores Tenstorrent: usar `tt-model pull` y `tt-model serve` para levantar un servidor de chat local en Blackhole sin GPU, adecuado para entornos con requisitos de soberanía de datos o sin acceso a hardware NVIDIA.
- Prototipado de endpoints de chat en un solo chip: el bundle expone un servidor HTTP en el puerto 20000, útil para validar integraciones con clientes compatibles con APIs de generación de texto antes de escalar.
- Inferencia de bajo consumo por token: al activar solo 2,5B de 15B parámetros, el modelo es adecuado para aplicaciones de generación de texto donde el throughput y la eficiencia energética importan más que el rendimiento máximo.
- Verificación de instalaciones y pipelines CI: `tt-model check` permite automatizar pruebas de humo de un despliegue Blackhole (por ejemplo, comprobar que el endpoint responde a una consulta de cálculo aritmético).
- Experimentación con cuantización bfp8 en Tenstorrent: el bundle sirve como referencia reproducible para desarrolladores que quieran medir el impacto de la exportación a bfp8 sobre los pesos originales de MiniCPM5-15B-A2.5B.
- Educación y laboratorios: al ser un proyecto comunitario con licencia Apache-2.0, el bundle se puede usar en cursos y talleres sobre aceleradores Tenstorrent, MoE y servidores de inferencia locales.
- Integración en entornos con hardware QuietBox 2 / P150: los tags del repo (p150, quietbox2) indican que el bundle está orientado a esos dispositivos, por lo que resulta una pieza lista para probar el stack de Xylolabs en ese hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Tampoco se han publicado metricas de latencia, throughput o aceleración frente a otras plataformas en la model card de este bundle.

## Requisitos de hardware

- Hardware objetivo: un chip Tenstorrent Blackhole (tags `blackhole`, `p150`, `quietbox2`).
- Sistema: x86-64 Linux.
- Software: TT-NN 0.83.0 y SFPI 7.96.0, instalados por el `install.sh` del bundle.
- Memoria: la model card no especifica VRAM ni memoria del dispositivo; al tratarse de un solo chip con pesos bfp8, el requisito se corresponde con la capacidad del Blackhole objetivo, pero no se da cifra explícita.
- GPU NVIDIA o AMD: el bundle está diseñado para Tenstorrent, no se documenta soporte en GPU.
- Opciones de despliegue: `tt-model` (pull/serve/check) sobre tensix-runner; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-15B-A2.5B-tt-model | 15B totales / 2,5B activos | no disponible | Apache-2.0 | Tenstorrent Blackhole | Bundle bfp8 para servidor de chat en un chip |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | no disponible | Apache-2.0 | GPU / CPU (según model card base) | Modelo base original |
| Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix | 15B totales / 2,5B activos | no disponible | Apache-2.0 | Tenstorrent | Export tensix, incluye carpeta bfp8 |

No se dispone en la información proporcionada de comparativas de rendimiento con otros modelos MoE de tamaño similar; se recomienda consultar la model card de openbmb/MiniCPM5-15B-A2.5B para benchmarks del modelo base.

## Limitaciones y advertencias

- El bundle no incluye información sobre sesgos, idiomas soportados ni context length, por lo que la evaluación debe remitirse a la model card del modelo base.
- No hay benchmarks publicados para este bundle; el rendimiento en tareas concretas frente al modelo base y frente a otros aceleradores está por medir.
- Riesgo de alucinación: no documentado, pero aplicable como en cualquier modelo de generación de texto con evaluaciones no publicadas.
- Plataforma exclusiva: solo funciona en Tenstorrent Blackhole con x86-64 Linux, TT-NN 0.83.0 y SFPI 7.96.0; no hay ruta GPU/CPU documentada.
- Versiones fijadas: las dependencias están pineadas por commit en `install.sh` y las versiones de TT-NN/SFPI son específicas, por lo que actualizaciones del stack pueden romper la compatibilidad.
- Despliegue en un solo chip: la escalabilidad horizontal y el soporte multi-dispositivo no están documentados.
- Licencia: Apache-2.0 permite uso comercial, pero el proyecto es comunitario y no está afiliado a Tenstorrent Inc., con las marcas registradas correspondientes.
- No se documenta soporte de tool calling ni de agentes; si se requieren, hay que verificar el comportamiento del modelo base.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-tt-model
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Export tensix con carpeta bfp8: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix/tree/108be9d5bd69bbae77579dc89aae896cb739ea3e/bfp8
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
