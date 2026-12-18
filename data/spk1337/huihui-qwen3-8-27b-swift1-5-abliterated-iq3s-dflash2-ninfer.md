# SPK1337/Huihui-Qwen3.8-27B-Swift1.5-Abliterated-IQ3S-DFlash2-NInfer

## Resumen

Huihui-Qwen3.8-27B-Swift1.5-Abliterated-IQ3S-DFlash2-NInfer es un artefacto de conversión y combinación de componentes publicado por el usuario SPK1337, no un modelo entrenado desde cero. Parte de tres piezas: los pesos de texto cuantizados IQ3_S del modelo Huihui-Qwen3.8-27B-abliterated (variante sin censura del Qwen3.8-27B de 27.000 millones de parámetros), un drafter DFlash2 preentrenado de z-lab para decodificación especulativa y el proyector de visión del Qwen3.8-27B original.

El resultado se empaqueta en formato propietario NInfer v3 (`.ninfer`, con bloques GGUF) de aproximadamente 13,99 GiB, pensado para ejecutarse en una RTX 4090 de 24 GB bajo Windows con el motor NInfer-all RTX 4090 (C++/CUDA, sm_89, CUDA 13.4). El autor reporta hasta 229,04 tokens/s de salida en una prueba de decodificación de 2.048 tokens con 32K de entrada, y 191,78 tokens/s con 160K de entrada, además de 63/63 peticiones HTTP correctas.

Su relevancia radica en que demuestra una ruta práctica para servir un modelo multimodal de 27B sin censura en hardware de consumo, combinando cuantización agresiva IQ3_S, decodificación especulativa (DFlash2 o MTP, seleccionables uno a la vez) y un servidor compatible con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.8-27B; no se detalla si es denso o MoE en la informacion disponible |
| Parametros totales | 27.000 millones (según el nombre del modelo base Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | No especificada en la model card; el benchmark reporta pruebas con 32K y 160K tokens de entrada, y se recomienda arrancar con 32K |
| Tipos de cuantizacion | IQ3_S con formatos de bloque mixtos GSQ-RCO (gguf_blocks_v1); el repo base ofrece variantes GGUF adicionales no detalladas |
| Idiomas soportados | en, zh, de |
| Licencia | Apache-2.0, preservando avisos de los modelos upstream |
| Formato de pesos | NInfer v3 `.ninfer` con bloques GGUF (`gguf_blocks_v1`); el modelo base upstream se distribuye en GGUF |

## Arquitectura y entrenamiento

El artefacto no implica entrenamiento nuevo: es una fusión de componentes. Los pesos de texto provienen de Huihui-Qwen3.8-27B-abliterated en su variante Swift-1.5 con cuantización GSQ-RCO IQ3_S, que incluye MTP (multi-token prediction). Sobre esa base se añade el drafter DFlash2 de z-lab/Qwen3.8-27B-DFlash2 para decodificación especulativa, y el proyector de visión del Qwen3.8-27B original, que debe habilitarse explícitamente en tiempo de ejecución.

La innovación técnica principal es la doble opción de aceleración especulativa: DFlash2 y MTP se seleccionan uno a la vez al arrancar el servidor. La cuantización IQ3_S con bloques GSQ-RCO reduce el peso a ~13,99 GiB, lo que permite cargar el modelo completo en una GPU de 24 GB. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. El término "abliterated" indica que se han eliminado o neutralizado direcciones de rechazo en los pesos, algo que conviene tratar como una modificación no auditada en el contexto de esta ficha.

## Capacidades

- Generación de texto y razonamiento en inglés, chino y alemán.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), con proyector de visión incluido pero desactivado por defecto.
- Decodificación especulativa mediante DFlash2 o MTP, seleccionable al inicio del servidor.
- Servidor local con API compatible con OpenAI, lo que facilita integrarlo en clientes y frameworks existentes.
- Monitor integrado en la ruta `/monitor` del servidor para inspeccionar uso de GPU, VRAM, temperatura, throughput, tasa de aceptación de DFlash2 y ocupación de KV.
- Modo sin censura ("uncensored") derivado de la variante abliterated.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Asistente local multimodal en estación de trabajo Windows: el modelo puede describir imágenes y responder preguntas sobre ellas activando el proyector de visión en el arranque, todo dentro de una única RTX 4090.
- Procesamiento de documentos largos: con ventanas de 32K a 160K tokens en las pruebas del autor, es adecuado para resumir o extraer información de contratos, informes o expedientes extensos en local.
- Generación de texto multilingüe en inglés, chino y alemán: útil para equipos que trabajan con documentación técnica en esos tres idiomas sin depender de servicios en la nube.
- Investigación sobre cuantización y decodificación especulativa: el artefacto permite comparar DFlash2 frente a MTP en el mismo modelo y hardware, con métricas de aceptación visibles en el monitor.
- Prototipado de aplicaciones con API compatible con OpenAI: al exponer un endpoint local, se puede conectar directamente a clientes existentes para pruebas de integración sin modificar código.
- Evaluación de modelos sin censura en entornos controlados: útil para estudiar el efecto de la abliteración en calidad y seguridad, siempre con revisión humana de las salidas.
- Inferencia offline en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, evita enviar datos sensibles a terceros.

## Benchmarks y rendimiento

Los únicos datos disponibles son mediciones del autor en una RTX 4090 el 19 de octubre de 2026, descritas como mediciones del lado del cliente sobre el servidor completo, no como mejoras aisladas de DFlash2.

| Metrica | Valor | Condiciones |
|---|---|---|
| Throughput de salida | 229,04 tokens/s | Prueba de decodificación de 2.048 tokens, entrada de ~32K |
| Throughput de salida | 191,78 tokens/s | Entrada de ~160K |
| Peticiones HTTP correctas | 63/63 | Servidor local |
| Tamano del archivo | 13,99 GiB | Reportado por el conversor local |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~13,99 GiB para los pesos en IQ3_S; con contexto de 32K y caché KV el consumo real debe caber en 24 GB, según el diseño del autor.
- GPU objetivo: NVIDIA RTX 4090 (Ada Lovelace, sm_89) con CUDA 13.4; el motor NInfer-all RTX 4090 está compilado específicamente para sm_89.
- No se documenta compatibilidad con A100, H100 ni otras GPU en la información disponible.
- Cabe en GPU de consumo de 24 GB (RTX 4090); no se indica soporte para GPUs de 16 GB o menos.
- Despliegue: motor NInfer-all RTX 4090 (binarios portables Windows x64, sin necesidad de CUDA Toolkit) o NInfer-all upstream; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 229,04 tokens/s con 32K de entrada y 191,78 tokens/s con 160K, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Huihui Qwen3.8-27B IQ3_S + DFlash2, NInfer) | 27B | No especificado; pruebas hasta 160K | 229,04 tok/s (32K) y 191,78 tok/s (160K) en RTX 4090, según autor | Apache-2.0 | Hugging Face, formato `.ninfer`, motor NInfer-all RTX 4090 |
| Huihui-Qwen3.8-27B-Uncensored-GSQ-RCO-IQ3S-Vision-DFlash2-MTP-NInfer (relacionado del mismo autor) | 27B | No especificado | Reporte histórico de 1.831 peticiones completadas; sin ranking directo | Apache-2.0 | Hugging Face, ~13,99 GiB |
| Qwen/Qwen3.8-27B (base upstream) | 27B | No disponible | No disponible | No disponible en la información | Hugging Face |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF | 27B | No disponible | No disponible | No disponible en la información | Hugging Face, GGUF |

Los benchmarks del artefacto relacionado y de este no son directamente comparables porque los workloads y las builds difieren, según advierte el propio autor.

## Limitaciones y advertencias

- Es una conversión comunitaria, no un modelo entrenado ni auditado; la calidad depende íntegramente de los componentes upstream.
- La variante abliterated elimina mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o dañino; requiere filtros y supervisión en producción.
- La cuantización IQ3_S introduce pérdida de precisión frente a los pesos originales; no hay evaluación publicada de esa degradación.
- El benchmark de 229 tokens/s es una medición puntual del autor en su propio servidor, no un ranking general; no debe extrapolarse a otras cargas.
- El formato `.ninfer` y el motor NInfer-all RTX 4090 son específicos de este ecosistema: no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- El motor está compilado para sm_89 (RTX 4090) en Windows; no se documenta funcionamiento en Linux ni en otras arquitecturas de GPU.
- El proyector de visión está incluido pero desactivado por defecto; hay que habilitarlo explícitamente.
- DFlash2 y MTP son excluyentes: solo se puede usar uno a la vez al arrancar el servidor.
- Solo se declaran inglés, chino y alemán; el rendimiento en español no está evaluado.
- La licencia Apache-2.0 se hereda de los componentes upstream; conviene revisar los avisos de cada modelo base antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/SPK1337/Huihui-Qwen3.8-27B-Swift1.5-Abliterated-IQ3S-DFlash2-NInfer
- Modelo relacionado: https://huggingface.co/SPK1337/Huihui-Qwen3.8-27B-Uncensored-GSQ-RCO-IQ3S-Vision-DFlash2-MTP-NInfer
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Portal del proyecto NInfer-all RTX 4090: https://spk-c.github.io/ninfer-all-rtx4090/
- Configurador de VRAM: https://spk-c.github.io/ninfer-all-rtx4090/configurator.html
- Benchmarks reproducibles: https://spk-c.github.io/ninfer-all-rtx4090/benchmarks.html
- Guía del monitor: https://spk-c.github.io/ninfer-all-rtx4090/monitor.html
- Código fuente: https://github.com/spk-c/ninfer-all-rtx4090
- Binarios Windows: https://github.com/spk-c/ninfer-all-rtx4090/releases/latest
- Guía de configuración RTX 4090: https://github.com/spk-c/ninfer-all-rtx4090/blob/master/docs/rtx4090.md
- NInfer-all upstream: https://github.com/iamwavecut/ninfer-all
