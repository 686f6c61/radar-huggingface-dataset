# raymerjacque/Electra-Micro-Vision-Q4_K_M-GGUF

## Resumen

Electra-Micro-Vision es un modelo multimodal de tipo imagen-texto desarrollado por MakuluLinux para su sistema operativo AI-OS (nombre en clave Rift) y para flujos de trabajo cotidianos en escritorios Linux de distintas distribuciones. Se trata de la variante con visión del modelo de texto Electra-Micro de 1,7B, ampliada a aproximadamente 2.000 millones de parámetros (1.728.801.600 según los pesos safetensors) y publicada en formato GGUF cuantizado Q4_K_M junto a un proyector multimodal independiente en F16.

El modelo combina un codificador visual con un núcleo lingüístico afinado mediante un pipeline de posentrenamiento en tres etapas (SFT, DPO de verificación y RLVR/GRPO en sandbox) orientado a tool calling, diagnóstico de fallos del sistema operativo, análisis de logs ruidosos y seguimiento estricto de instrucciones. Su propuesta de valor es ofrecer comprensión de imágenes y capturas de pantalla, OCR y razonamiento sobre CLI en un tamaño que cabe en GPUs de 2 a 4 GB y en portátiles antiguos.

La relevancia actual del modelo reside en su enfoque de despliegue local y ligero para automatización de sistemas y asistencia técnica en Linux, con artefactos separados que permiten conservar intacto el codificador visual mientras se afina únicamente el modelo de lenguaje. La licencia es lfm1.0 (etiquetada como "other" en Hugging Face).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual + proyector + núcleo de lenguaje); detalles internos no disponibles |
| Parametros totales | 1.728.801.600 (aprox. 2,0B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (MAX_LEN de entrenamiento) |
| Tipos de cuantizacion | Q4_K_M para el núcleo de lenguaje; F16 para el proyector multimodal (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en el repo) |
| Formato de pesos | GGUF (núcleo Q4_K_M y mmproj F16); safetensors referenciados para el recuento de parámetros |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal compuesta por un núcleo de lenguaje cuantizado a 4 bits (Q4_K_M) y un codificador visual con su proyector multimodal en precisión F16, distribuidos como dos artefactos GGUF separados que se cargan conjuntamente en llama-server. El posentrenamiento se aplicó mediante LoRA dirigida exclusivamente a las capas del modelo de lenguaje (r=32, lora_alpha=64), manteniendo congelados los pesos de visión y proyector para preservar la precisión de OCR y la lectura de capturas de pantalla.

El pipeline de entrenamiento consta de tres etapas: SFT con un corpus de 941 trayectorias de alta señal (incluyendo 217 episodios densos de backend de sistema operativo, con una media de 19,46 turnos, 100% de uso de herramientas y 113 bucles reales de recuperación ante códigos de salida distintos de cero); DPO contrastivo de verificación con 300 pares orientado a penalizar el cierre prematuro y las afirmaciones de finalización sin verificar; y RLVR/GRPO en sandbox con 680 prompts deterministas que verifican suites de unittest de Python, el enrutamiento exacto según un esquema JSON de 16 herramientas y comprobaciones estrictas de límites y formato. El entrenamiento se realizó en BF16 nativo con enmascaramiento de pérdida solo sobre el asistente.

## Capacidades

- Generación de texto y razonamiento paso a paso con trazas de verificación (etiquetas think).
- Comprensión de imágenes y capturas de pantalla, con lectura de interfaces de usuario y OCR.
- Tool calling con un esquema JSON de 16 herramientas y enrutamiento estricto.
- Razonamiento multi-paso con flujos de inspección, acción y verificación.
- Diagnóstico de fallos del sistema operativo: recuperación de sintaxis de unidades systemd, alternativas ante binarios ausentes, corrección de pipelines bash con set -e y reparación de parsers JSON de telemetría.
- Triaje de información relevante en logs ruidosos (needle-in-a-noisy-log).
- Pipelines de archivo y CLI con verificación previa a la finalización (por ejemplo, tar -tzf).
- Guardarraíles ante objetivos ausentes y operaciones no destructivas.
- Conocimiento de Linux entre distribuciones (Ubuntu, Debian, Arch, Fedora, openSUSE, NixOS, contenedores).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistencia técnica en escritorio Linux: el modelo puede analizar capturas de pantalla de errores y diálogos del sistema para identificar la causa probable y proponer comandos de diagnóstico, aprovechando su entrenamiento específico en recuperación de fallos.
- Automatización de operaciones con CLI: integrado en scripts o agentes, puede enrutar peticiones hacia un conjunto de 16 herramientas y ejecutar flujos de inspección, acción y verificación sobre sistemas Ubuntu, Debian o Fedora.
- Triaje de logs de servidor: dado un log extenso y ruidoso, el modelo localiza la línea relevante y propone la corrección, una tarea para la que fue entrenado explícitamente con episodios de needle-in-a-noisy-log.
- Lectura de interfaces y OCR en flujos de QA: al conservar el codificador visual sin alteraciones, resulta adecuado para extraer texto de capturas y verificar el estado de aplicaciones en pruebas automatizadas de interfaz.
- Asistencia a desarrolladores en terminales con recursos limitados: su tamaño Q4_K_M de aproximadamente 1,02 GiB permite ejecutarlo en portátiles antiguos con 2 a 4 GB de VRAM como ayudante de codificación y resolución de errores de compilación.
- Integración en imágenes de sistema operativo AI-OS: el modelo está pensado como componente local de un sistema operativo con IA, donde puede atender consultas de configuración, recuperación y automatización sin depender de la nube.
- Soporte en contenedores y DevOps: puede diagnosticar fallos en Docker o Podman, interpretar salidas de comandos y proponer correcciones no destructivas antes de aplicar cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,4 GB en total para los artefactos publicados (unos 1,02 GiB del núcleo Q4_K_M más unos 361 MiB del proyector F16), con overhead adicional de la aplicación de inferencia.
- GPU recomendadas: cualquier GPU con 2 a 4 GB de VRAM; el autor indica que está pensado para GPUs de 2 a 4 GB y portátiles antiguos.
- Cabe en GPU de consumo: sí, en tarjetas de gama baja y en equipos con 4 GB o más de VRAM; también es viable en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp y llama-server (con los flags -m para el GGUF y --mmproj para el proyector); otros runners compatibles con GGUF no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Electra-Micro-Vision (este) | ~2,0B | 4096 | Sí | lfm1.0 | GGUF en Hugging Face |
| Electra-Micro (texto) | 1,7B | no disponible | No | lfm1.0 (según repo del autor) | GGUF en Hugging Face |
| Alternativas multimodales ligeras | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio registra cero descargas y cero likes, por lo que no existe validación externa de su comportamiento en producción.
- La model card no documenta sesgos conocidos ni evaluación de alucinación; al ser un modelo de 2B, el riesgo de afirmaciones incorrectas en razonamiento complejo es relevante.
- La ventana de contexto está limitada a 4096 tokens, insuficiente para logs o documentos muy extensos sin fragmentación.
- No se especifican los idiomas soportados; el entrenamiento parece centrado en inglés técnico y flujos de Linux.
- La licencia lfm1.0 (etiquetada como "other") impone condiciones que deben revisarse antes de cualquier uso comercial; no se detallan en la información disponible.
- El modelo está optimizado para tareas de sistema operativo, CLI y tool calling; su rendimiento en dominios generales o conversación abierta puede ser limitado.
- El uso de dos artefactos separados (GGUF y mmproj) exige configurar correctamente el runner; una carga incorrecta del proyector desactiva la capacidad visual.
- No hay garantía de compatibilidad con todos los runners GGUF más allá de llama.cpp/llama-server.

## Enlaces

- Hugging Face: https://huggingface.co/raymerjacque/Electra-Micro-Vision-Q4_K_M-GGUF
- Modelo de texto relacionado (Electra-Micro): no disponible en la información proporcionada
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada
