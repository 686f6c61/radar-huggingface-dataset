# tamperproofai/Qwen-Image-2.1-Turbo-Q4_0-seal

## Resumen

Qwen-Image-2.1-Turbo-Q4_0-seal es un paquete cifrado en formato `SEALPKG1` que encapsula el modelo de generacion texto-imagen Qwen/Qwen-Image-2.1 (en su variante Turbo y cuantizada a Q4_0) para permitir inferencia local protegida sin pesos en texto plano en disco ni en RAM masiva. Lo publica tamperproofai (Tamper Proof AI) sobre el modelo base de Qwen, con pipeline text-to-image.

El problema que resuelve es la exposicion de pesos propietarios o sensibles durante el despliegue local: el contenedor emplea ChaCha20-Poly1305 (RFC 8439), reparto modular 2-de-2 de los pesos y un esqueleto GGUF cifrado, con rechazo fail-closed ante manipulacion de 1 bit. El artefacto ocupa 4,14 GiB (`model.seal`) y esta pensado para Apple Silicon con 16+ GB de RAM y Linux x86_64 con 16+ GB.

Es relevante ahora porque cubre la brecha entre modelos abiertos (licencia Apache 2.0 del base) y despliegue con garantias de integridad criptografica, ofreciendo compatibilidad declarada con ecosistemas locales (Ollama, LM Studio, llama.cpp, vLLM, MLX). No obstante, el modelo no incluye datos publicos de arquitectura, parametros, contexto ni idiomas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base text-to-image Qwen/Qwen-Image-2.1; empaquetado como GGUF `SEALPKG1`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (`Q4_MOD16`, group_size=32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor cifrado `SEALPKG1` sobre GGUF (`model.seal`, 4,14 GiB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo (familia del transformer, atencion, parametros) en la informacion proporcionada. Lo que se conoce es que el paquete deriva de `Qwen/Qwen-Image-2.1` en variante Turbo, y que el artefacto se compila con el backend Universal GGUF (`--backend ggml`) de Tamper Proof AI. La cuantizacion Q4 proviene de `abenzerps/Qwen-Image-2.1-Turbo-Quantized` (archivo `qwen-image-2.1-turbo-Q4_0.gguf`).

La innovacion tecnica destacable no esta en el entrenamiento (no se documentan tokens, composicion del dataset, RLHF ni DPO), sino en el empaquetado criptografico: proteccion RFC 8439 ChaCha20-Poly1305 AEAD, reparto modular 2-de-2 de pesos, esqueleto GGUF cifrado y rechazo fail-closed de 1 bit de manipulacion (7,9997 b/B). El paquete no incluye claves privadas (`Private Keys Included: false`). El artefacto tiene SHA-256 `638d075c0695083f8d3fb600a8873d1b4a369ca6bdbf745aa1a3e53ccbedb1ec`.

## Capacidades

- Generacion de imagenes a partir de texto (pipeline text-to-image) heredada de Qwen-Image-2.1.
- Inferencia local protegida con verificacion de integridad SHA-256 y cabecera firmada `X-Seal-Receipt` en cada respuesta.
- Ejecucion mediante servidor local compatible con interfaces OpenAI (`/v1/completions`, `/v1/chat/completions`, `/v1/models`).
- Compatibilidad declarada con Ollama, Open WebUI, AnythingLLM, MLX LM, LM Studio, Jan, Msty, llama.cpp (`llama-server`), vLLM y SGLang a traves de `seal serve`.
- Inferencia de tensores directa mediante `seal run --input-npy / --output-npy` e inspeccion de metadatos AEAD (`--info`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingue ni vision/audio.

## Casos de uso

- Despliegue local de generacion de imagenes en estaciones de trabajo Apple Silicon: usar `seal serve` como proxy local compatible con OpenAI y consumir la API desde un cliente de generacion de imagenes, manteniendo los pesos cifrados en disco.
- Proteccion de activos en entornos corporativos: sirve para ejecutar un modelo text-to-image propiedad de la organizacion sin exponer pesos en texto plano en disco ni en RAM masiva, con verificacion fail-closed de manipulacion de 1 bit.
- Integracion en pipelines con Ollama o LM Studio: redirigir `OLLAMA_HOST` o configurar la Custom OpenAI Base URL en `http://127.0.0.1:<puerto>/v1` permite sustituir un servidor de inferencia local sin cambiar el cliente.
- Auditoria y trazabilidad: la cabecera `X-Seal-Receipt` firmada en cada respuesta permite registrar que la inferencia se ejecuto sobre el contenedor verificado, util en pipelines regulados.
- Generacion de imagenes en desarrollo de videojuegos o diseno generativo: con 4,14 GiB de artefacto y requisito de 16+ GB de RAM, encaja en estaciones de trabajo con GPU consumer/hardware Apple.
- Pruebas de inferencia tensorial en Python: cargar `input.npy` y obtener `output.npy` para validar el contenedor antes de integrarlo en un servidor mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM/VRAM: 16+ GB de RAM declarados para macOS Apple Silicon y Linux x86_64.
- GPU recomendadas: no especificadas; el modelo declara soporte en Apple Silicon y en Linux x86_64. No se indican modelos concretos como A100, H100 o RTX 4090.
- Cabida en GPU consumer: con 4,14 GiB de artefacto en Q4_0 y requisito de 16+ GB de RAM, es viable en configuraciones consumer de gama alta, aunque el autor no lista GPUs concretas.
- Opciones de despliegue: `seal-runtime` (v0.1.0) como CLI; `seal serve` expone API compatible con Ollama (`--port 11434`), MLX LM (`8080`), LM Studio (`1234`), llama.cpp/vLLM/SGLang (`8000`).
- Latencia y throughput: no disponibles.
- Instalacion: `pip install` de los wheels `seal_runtime-0.1.0-py3-none-macosx_13_0_arm64.whl` (macOS Apple Silicon) o `seal_runtime-0.1.0-py3-none-manylinux_2_28_x86_64.whl` (Linux x86_64).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano artefacto | Licencia | Proteccion | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Turbo-Q4_0-seal | Text-to-image, Q4_0 cifrado | 4,14 GiB | apache-2.0 | SEALPKG1 cifrado, verificado SHA-256 | HF tamperproofai |
| Qwen/Qwen-Image-2.1 (base) | Text-to-image | no disponible | no disponible en la informacion | no | HF Qwen |
| abenzerps/Qwen-Image-2.1-Turbo-Quantized | Text-to-image Q4_0 GGUF | no disponible | no disponible en la informacion | no | HF abenzerps |

## Limitaciones y advertencias

- No se documentan datos de arquitectura, parametros, contexto, idiomas ni benchmarks en la informacion disponible; la evaluacion tecnica del modelo se limita a su empaquetado.
- El uso de `seal serve` depende del runtime propietario `seal-runtime`; la compilacion de nuevos modelos con `seal compile` requiere licencia de Seal, aunque la ejecucion de modelos ya sellados usa el runtime publico gratuito.
- La inferencia solo es compatible con la interfaz expuesta por `seal serve`; no se garantiza que todas las capacidades de llama.cpp, vLLM o Ollama esten disponibles a traves del proxy.
- El modelo base esta bajo licencia Apache 2.0, pero el contenedor cifrado y el runtime propietario pueden imponer restricciones adicionales no detalladas en la model card.
- No se incluyen claves privadas en el paquete; cualquier manipulacion de 1 bit provoca rechazo fail-closed, lo que puede bloquear el despliegue si no se verifica correctamente el SHA-256 frente a `seal-manifest.json`.
- Riesgo de alucinacion y sesgos: no evaluables con la informacion disponible, al ser un modelo de generacion de imagenes.
- Estado del repositorio: 0 descargas y 1 like en el momento de crear la ficha; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/tamperproofai/Qwen-Image-2.1-Turbo-Q4_0-seal
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Cuantizado origen: `abenzerps/Qwen-Image-2.1-Turbo-Quantized` (referenciado en la model card)
- Documentacion quickstart: https://tamperproof.io/docs/quickstart/
- Referencia SDK: https://tamperproof.io/docs/reference/sdk/
- Contacto / licencia de Seal: https://tamperproof.io/contact/
- Repositorio seal-runtime (releases): https://github.com/tamperproofai/seal-runtime/releases/download/v0.1.0/seal_runtime-0.1.0-py3-none-macosx_13_0_arm64.whl y https://github.com/tamperproofai/seal-runtime/releases/download/v0.1.0/seal_runtime-0.1.0-py3-none-manylinux_2_28_x86_64.whl
