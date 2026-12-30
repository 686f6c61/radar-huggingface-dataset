# ngocchau-ai/Qwen4-35b-BEN-12x-archive

## Resumen

Qwen4-35b-BEN-12x-archive es una compresión asimétrica experimental del modelo MoE Qwen4-35B-A3B de Qwen, publicada por ngocchau-ai el 27 de diciembre de 2026. Reduce el modelo de texto completo de 111,04 GB (pesos BF16) a un único archivo GGUF de 9,28 GB, una relación de compresión de 11,97x, manteniendo el mismo número de parámetros declarados en el Hub: 38.222.186.864.

El objetivo no es igualar al original, sino ofrecer una versión ejecutable en CPU sin GPU, con un programa listo para usar en Windows y Linux que expone una API compatible con OpenAI en `/v1/chat/completions`. El autor declara aproximadamente 2,4 veces más velocidad de generación que el modelo BF16 original en el mismo procesador, pero también advierte de que la pérdida de calidad es mayor que en sus builds más grandes (como Qwen4-35b-NC-z3) y de que sus benchmarks aún no están completos.

Es relevante porque propone una técnica distinta de la cuantización tradicional: separa el modelo en un núcleo de 6,10 GB y una tabla de búsqueda (lookup table) de 3,18 GB comprimida desde 41 GB, e incluye un lector propio integrado en llama.cpp. La compilación solo incluye la parte de texto: quedan fuera la visión y las capas de predicción multi-token.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según el nombre del modelo base Qwen/Qwen4-35B-A3B; detalles internos no disponibles) |
| Parametros totales | 38.222.186.864 (metadatos del Hub del checkpoint comprimido) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 por defecto en los comandos de ejemplo; ampliable a 32768 con `-c 32768` (almacenamiento de la memoria de texto en 8 bits para ahorrar RAM) |
| Tipos de cuantizacion | Compresión asimétrica propietaria de NgocChau-AI (núcleo + tabla de búsqueda); no se describen niveles estándar tipo Q4_K_M/Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF propietario (compatible solo con el lector incluido en el repositorio) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base más allá de que es un MoE con 35B de parámetros totales y nomenclatura A3B (lo que sugiere unos 3B activos, dato no confirmado en la documentación proporcionada). Tampoco hay datos sobre el dataset de entrenamiento, número de tokens, composición, ni si se aplicó RLHF, DPO u otro tipo de ajuste.

La innovación técnica documentada pertenece al proceso de compresión, no al entrenamiento. El autor denomina «proceso de compresión asimétrica NgocChau-AI» a una técnica que divide los pesos en dos componentes: un núcleo de 6,10 GB (`Qwen4-35B-A3B-NC-12x-core.gguf`) y una tabla de búsqueda de 3,18 GB (`Qwen4-35B-A3B-NC-12x-table.bg`) que en el original ocupaba 41 GB. Ambos se empaquetan también en un único archivo de 9,28 GB, byte a byte equivalente. Al iniciar, el programa crea un archivo placeholder (`*.placeholder`) que aparece como de 41 GB pero ocupa unos pocos KB, por lo que el sistema de archivos debe soportar archivos dispersos (NTFS, ext4, xfs, btrfs; no exFAT ni FAT32). La inferencia se realiza mediante bins de llama.cpp modificados en el propio repositorio, con los parámetros `--ple` para la tabla y `--cache-ram 0`.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Exposición de API compatible con OpenAI en `/v1/chat/completions` para integración en aplicaciones.
- Interfaz de chat en navegador servida por `Qwen4-nen` en `http://localhost:9931`.
- Ejecución completamente en CPU sin GPU, sin instalación y sin conexión a internet durante el uso.
- Modo de lectura de documentos largos mediante `-c 32768` con memoria de texto almacenada en 8 bits.
- Razonamiento, código, matemáticas, tool calling, capacidades de agente, modo de pensamiento (etiquetas think), visión o audio: no disponible en la información proporcionada. La visión queda explícitamente excluida de esta compilación.
- Idiomas: no disponible.

## Casos de uso

- Despliegue en equipos sin GPU: el modelo se ejecuta en cualquier CPU x86 de 64 bits con AVX2 (mayoritariamente desde 2013) y 16 GB de RAM con el programa `Qwen4-nen`, lo que permite probar un modelo de 35B en portátiles o estaciones de trabajo sin tarjeta gráfica.
- Servicio local compatible con OpenAI: `llama-server` con el lector incluido expone `/v1/chat/completions`, de modo que herramientas y SDK que ya hablan el protocolo de OpenAI pueden apuntar a `http://localhost:9931` sin cambios de código.
- Prototipado offline en entornos aislados: la ejecución no requiere internet, lo que resulta adecuado para validar flujos de conversación en máquinas sin conectividad o con políticas de datos restrictivas.
- Análisis de documentos extensos en local: con `-c 32768` y la memoria de texto en 8 bits se pueden procesar documentos largos manteniendo el consumo de RAM estable, según la versión 2 del programa.
- Evaluación de técnicas de compresión: el repositorio separa núcleo y tabla, lo que permite a investigadores medir el impacto de la tabla de búsqueda sobre la calidad y la velocidad de forma aislada.
- Integración en pipelines de chat ligero: el servidor incluido acepta `-c 4096 -np 1 --cache-ram 0`, una configuración de un solo slot pensada para uso interactivo de un único usuario.
- Distribución portable en Windows o Linux: el paquete `Qwen4-nen` (7 MB) más el GGUF de 9,28 GB permiten montar un entorno de chat sin instalación previa.

## Benchmarks y rendimiento

El autor declara que sus benchmarks no están completos y que la sección de calidad quedó truncada en la información disponible. El único dato numérico de rendimiento publicado es la velocidad: aproximadamente 2,4 veces más rápida que el modelo BF16 original en el mismo procesador durante la generación de texto. No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- RAM: 16 GB para el archivo único con `Qwen4-nen`; unos 8 GB libres para la versión de archivos separados (core + tabla), más 10 GB de espacio en disco.
- Disco: 9,28 GB para el GGUF único, o 6,10 GB + 3,18 GB en la versión separada; sistema de archivos con soporte de archivos dispersos (NTFS, ext4, xfs, btrfs).
- CPU: Intel o AMD de 64 bits con AVX2 (la mayoría desde 2013).
- GPU: no se requiere ni se soporta. No hay soporte para GPU, ARM ni macOS según la documentación.
- Windows: 10 o posterior con los bins `windows/llama-server.exe` y `llama-cli.exe` (19 MB cada uno); solo probado bajo Wine en Linux, no en un equipo Windows real, y el ejecutable no está firmado.
- Linux: x86-64 con `linux/llama-server` y `linux/llama-cli` (22 MB cada uno).
- Despliegue: únicamente el `llama-server`/`llama-cli` modificado incluido en el repositorio o el programa `Qwen4-nen`. No es compatible con Ollama, LM Studio ni llama.cpp oficial.
- Memoria en conversaciones largas: la versión 2 del programa corrige un crecimiento de hasta 2 GB de RAM en chats largos y lo mantiene estable; con `-c 32768` la memoria de texto se guarda en 8 bits.
- Latencia y throughput: no se publican tokens por segundo concretos, solo la relación de 2,4x frente al BF16 en el mismo procesador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35b-BEN-12x-archive | 38.222.186.864 (comprimido a 9,28 GB) | 4096 por defecto; 32768 opcional | ~2,4x velocidad que BF16; benchmarks incompletos | Apache 2.0 | Hugging Face, solo CPU x86 AVX2 |
| Qwen/Qwen4-35B-A3B (original BF16) | mismos parámetros que el MoE base | no disponible | referencia BF16 | no disponible | Hugging Face |
| Qwen4-35b-NC-z3 (ngocchau-ai) | no disponible | no disponible | mayor calidad que la 12x según el autor | no disponible | Hugging Face |

Otras alternativas de cuantización estándar de Qwen4-35B-A3B en GGUF (por ejemplo, builds de tercios) no se han documentado en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad declarada por el autor: esta compilación «pierde claramente más que las versiones más grandes»; recomienda usar Qwen4-35b-NC-z3 si hay espacio.
- Benchmarks incompletos: el propio autor pide verificar los resultados.
- Formato propietario: ni Ollama, ni LM Studio, ni llama.cpp oficial pueden abrir ni el archivo único ni los archivos separados.
- Sin soporte de GPU, ARM ni macOS; sin soporte para Windows sin probar más allá de Wine.
- El ejecutable de Windows no está firmado y puede generar avisos de seguridad.
- El archivo `.placeholder` requiere sistemas de archivos con soporte de archivos dispersos; en exFAT o FAT32 no funcionará.
- No incluye visión ni capas de predicción multi-token.
- Idiomas soportados no documentados.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el formato de pesos y el lector propietario condicionan la portabilidad.
- Versión del programa: si se descargó antes del 28 de diciembre de 2026, debe reemplazarse por la v2 por el problema de consumo de RAM en conversaciones largas.

## Enlaces

- [ngocchau-ai/Qwen4-35b-BEN-12x-archive en Hugging Face](https://huggingface.co/ngocchau-ai/Qwen4-35b-BEN-12x-archive)
- [Qwen/Qwen4-35B-A3B (modelo base)](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [ngocchau-ai/Qwen4-35b-NC-z3 (versión de mayor calidad del mismo autor)](https://huggingface.co/ngocchau-ai/Qwen4-35b-NC-z3)
- [Foro de discusiones (Community) del repositorio](https://huggingface.co/ngocchau-ai/Qwen4-35b-BEN-12x-archive/discussions)
