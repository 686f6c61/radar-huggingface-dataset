# Untitled-Story/KotoLite-JVNV-F1-ONNX

## Resumen

KotoLite JVNV F1 Demo ONNX es un modelo de sintesis de voz (text-to-speech) en japones publicado por Untitled-Story, empaquetado como un unico archivo ONNX de 73,02 MiB listo para ejecutarse en el navegador mediante WebAssembly. Se trata de la variante de voz concreta del proyecto KotoLite v1.0, derivado de Style-Bert-VITS2 / Bert-VITS2, y esta ajustada especificamente sobre el corpus de voz JVNV (voz F1, 156 clips).

El modelo es relevante porque demuestra una inferencia TTS completamente en cliente, sin servidor: su arquitectura "BERT-free" elimina la dependencia de un modelo de lenguaje de gran tamano en la entrada, lo que reduce drasticamente el tamano del artefacto y permite una ejecucion viable en WASM. Incluye un vocabulario japones bloqueado de 6.000 caracteres (新字新仮名), una cola de decodificacion de alta frecuencia de muestreo en FP16 y cinco anclas de estilo normalizadas.

Este repositorio se separa deliberadamente del modelo base destilado solo con texto (`Untitled-Story/KotoLite`) porque el checkpoint de voz esta ajustado sobre JVNV, con licencia CC BY-SA 4.0. El modelo tiene descargas y likes registrados en cero, con fecha de creacion 2026-12-25.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neural derivado de Style-Bert-VITS2 / Bert-VITS2, variante "BERT-free" (sin modelo de lenguaje de entrada); backbone en ONNX con cuantizacion mixta por niveles (INT8 en backbone + FP16 en cola `/dec/` de alta frecuencia de muestreo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; vocabulario de entrada fijado en 6.000 caracteres) |
| Tipos de cuantizacion | ONNX de precision mixta por niveles: INT8 en backbone + FP16 en cola `/dec/` de alta frecuencia de muestreo (73,02 MiB) |
| Idiomas soportados | japones (ja), con vocabulario de 6.000 caracteres en 新字新仮名 |
| Licencia | CC BY-SA 4.0 (modelo y checkpoint de voz); codigo y arquitectura bajo AGPL-3.0 |
| Formato de pesos | ONNX (`F1_tiered.onnx`), anclas en NumPy (`F1_anchors.npy`, 5,1 KiB, `[5, 256]` float32), vocabulario JSON (`char_vocab.json`, 86 KiB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Style-Bert-VITS2 / Bert-VITS2, una familia de TTS neuronal basada en VITS con modelado de estilo, pero en la variante "BERT-free": prescinde del codificador BERT en la entrada, lo que elimina un componente pesado y permite reducir el artefacto a un unico archivo ONNX de 73,02 MiB apto para ejecucion en navegador via WASM. La inferencia se controla mediante un vocabulario japones bloqueado de 6.000 caracteres (新字新仮名) y cinco anclas de estilo WeSpeaker unit-normalizadas de dimension 256 (`F1_anchors.npy`).

El ajuste fino de la voz F1 se ha realizado sobre el corpus JVNV (156 clips, CC BY-SA 4.0). El modelo base destilado solo con texto de `Untitled-Story/KotoLite` se entreno exclusivamente con Aozora Bunko (CC-BY-4.0) y Wikipedia en japones (CC-BY-SA-3.0). No se dispone de datos sobre numero de tokens, composicion detallada del dataset de entrenamiento ni sobre procedimientos de RLHF/DPO.

## Capacidades

- Sintesis de voz (TTS) en japones a partir de texto con caracteres japoneses dentro del vocabulario bloqueado de 6.000 caracteres (新字新仮名).
- Control de estilo mediante anclas de estilo WeSpeaker (5 anclas normalizadas de dimension 256).
- Inferencia en cliente sin servidor, via ONNX + WebAssembly, mediante el demo de https://kotolite.untitled-story.org/inference/.
- Decodificacion de alta fidelidad en la cola `/dec/` en FP16, con backbone cuantizado a INT8.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio de entrada ni multilingue fuera del japones.

## Casos de uso

- Demo interactivo en navegador: el modelo esta disenado para el demo WASM de KotoLite, permitiendo a usuarios probar sintesis de voz en japones sin servidor ni envio de datos a la nube, gracias a su unico archivo ONNX de 73,02 MiB.
- Lectura de textos japoneses en aplicaciones web: integrar `F1_tiered.onnx`, `F1_anchors.npy` y `char_vocab.json` en una pagina web para leer articulos o avisos en japones usando el vocabulario de 6.000 caracteres.
- Narracion en aplicaciones de lectura/accesibilidad offline: al ejecutarse en WASM en cliente, es adecuado para apps que necesitan TTS en japones sin conexion ni backend, con requisitos de despliegue minimos.
- Prototipado de voces con control de estilo: usar las cinco anclas WeSpeaker para variar el estilo de la voz F1 en pruebas de producto antes de entrenar un modelo propio.
- Generacion de audio para contenido japonés en entornos con restricciones de privacidad: al no requerir servidor, el texto no sale del navegador, lo que encaja con casos donde el contenido es sensible.
- Integracion en pipelines de sintesis por lotes: la variante ONNX cuantizada puede servir como linea base rapida para comparar con otras voces del mismo proyecto (FVNV/other F1) antes de escalar a un despliegue de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto pesa 73,02 MiB en disco y esta pensado para ejecucion en cliente (nav egador/WASM), no para servidores GPU.
- GPU recomendadas: no disponible; dada la cuantizacion INT8 + FP16 y el tamano reducido, no se requieren GPU dedicadas para el demo WASM.
- Cabe en consumer GPU: si, pero el caso de uso principal es CPU en navegador via WASM; no se detallan modelos concretos de GPU consumer.
- Opciones de despliegue: ONNX Runtime en navegador (WASM) para el demo oficial; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS ONNX).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / vocabulario | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KotoLite JVNV F1 ONNX | TTS VITS "BERT-free" ONNX | no disponible | Vocabulario de 6.000 caracteres japoneses (新字新仮名) | ja | CC BY-SA 4.0 (modelo), AGPL-3.0 (codigo) | Repo de 0,1 GB en HF, demo WASM |
| KotoLite base (Untitled-Story/KotoLite) | TTS texto destilado | no disponible | no disponible | ja | no disponible en la informacion | HF |
| Style-Bert-VITS2 / Bert-VITS2 | TTS VITS con BERT | no disponible | no disponible | multiple | AGPL-3.0 (codigo base) | GitHub |

No se dispone de datos de rendimiento para realizar una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el modelo hereda los posibles sesgos del corpus JVNV (156 clips de una unica voz F1) y del dataset base (Aozora Bunko y Wikipedia japonesa).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de prosodia o pronunciacion incorrecta fuera del vocabulario de 6.000 caracteres bloqueado.
- Limitaciones de idioma: solo japones (ja); el vocabulario esta bloqueado a 6.000 caracteres en 新字新仮名, por lo que caracteres fuera de ese inventario no se procesaran correctamente.
- Restricciones de licencia: el checkpoint de voz esta bajo CC BY-SA 4.0, lo que obliga a compartir obras derivadas bajo la misma licencia y a atribuir; el codigo y la arquitectura KotoLite estan bajo AGPL-3.0, con obligaciones de copyleft en caso de redistribucion o servicio en red.
- Caveat para produccion: se trata de un "demo model", no de un checkpoint de produccion; no hay benchmarks publicados, el repositorio tiene 0 descargas y 0 likes, y el modelo depende de archivos auxiliares (`F1_anchors.npy`, `char_vocab.json`) que deben desplegarse junto al ONNX.
- El modelo no sustituye a un TTS de servidor para cargas de alta concurrencia: su orientacion es la inferencia en cliente via WASM.

## Enlaces

- Hugging Face: https://huggingface.co/Untitled-Story/KotoLite-JVNV-F1-ONNX
- Modelo base: https://huggingface.co/Untitled-Story/KotoLite
- Codigo y arquitectura: https://github.com/Untitled-Story/KotoLite
- Demo WASM: https://kotolite.untitled-story.org/inference/
- Corpus JVNV: https://sites.google.com/site/shinnosuketakamichi/research-topics/jvnv_corpus
