# rasmusjs/borealis2-e4b-q4_k_m

## Resumen

Borealis 2 E4B es un modelo de lenguaje en formato GGUF, cuantizado a Q4_K_M, derivado de NbAiLab/borealis2-e4b-preview. El modelo original lo desarrolla el National Library of Norway (NbAiLab) y esta construido sobre la arquitectura Gemma 4 en su variante E4B, orientada a la modalidad de texto y con especial atencion al noruego. Esta publicacion concreta la realiza el usuario rasmusjs y su valor practico es ofrecer una version lista para ejecutar en llama.cpp con un tamano de fichero de 4,98 GB, lo que facilita el despliegue en hardware modesto.

El modelo cuenta con 8.189.157.930 parametros totales segun los pesos en safetensors del modelo base, y el fichero GGUF resultante ocupa aproximadamente 5 GB con 4,85 bits por peso. La cuantizacion Q4_K_M es un equilibrio habitual entre calidad y consumo de memoria, pensada para inferencia local en CPU o GPU de consumo. El autor indica que ha sido probado con la build b107-218c576 de llama.cpp y que responde correctamente a prompts en noruego.

La relevancia de esta ficha radica en que permite evaluar rapidamente una opcion de inferencia local para noruego sobre una base Gemma 4, con licencia nb-license-1.0 y restricciones de uso. Al tratarse de una preview y de una cuantizacion de un tercero, conviene tratarla como material de experimentacion mas que como un despliegue de produccion consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 E4B (modalidad de texto), segun la model card |
| Parametros totales | 8.189.157.930 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (4,85 BPW); el autor no documenta otras variantes en este repo |
| Idiomas soportados | Noruego (etiqueta `norwegian`); lista completa no disponible |
| Licencia | nb-license-1.0 (etiqueta `other` en Hugging Face) |
| Formato de pesos | GGUF (`borealis2-e4b-q4_k_m.gguf`, 4,98 GB) |

## Arquitectura y entrenamiento

La model card identifica el modelo como Gemma 4 E4B en su modalidad de texto. El proceso de publicacion consiste en convertir el modelo base NbAiLab/borealis2-e4b-preview a GGUF con el script `convert_hf_to_gguf.py` de llama.cpp y cuantizarlo despues con `llama-quantize`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

El autor senala que esta es una cuantizacion solo de texto y que, para entrada de imagen, seria necesario convertir un fichero mmproj desde el repositorio original y pasarlo con `--mmproj`. Tambien recomienda compilar llama.cpp con `-DGGML_NATIVE=ON` en un Intel Xeon Gold 6542Y (Emerald Rapids) para habilitar AVX-512 y AMX, lo que sugiere que el rendimiento en CPU puede aprovechar instrucciones vectoriales modernas. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` y la prueba con un prompt en noruego indican uso dialogico basico.
- Soporte de noruego: el autor valida una respuesta correcta a "Hva er hovedstaden i Norge?" ("Hovedstaden i Norge er Oslo.").
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que puede servirse mediante una API compatible con el formato de endpoints habitual.
- Inferencia local con llama.cpp: el repo incluye instrucciones para lanzar `llama-server` con un contexto de 8192 tokens.
- Capacidad multimodal potencial: el modelo base parece admitir imagen, pero esta cuantizacion es solo de texto; la vision requeriria un mmproj adicional.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistencia conversacional en noruego: el modelo puede gestionar dialogos multi-turno en noruego y servir como base para un chatbot local, gracias a que el autor valida respuestas en ese idioma y el formato GGUF permite ejecutarlo con llama.cpp.
- Despliegue en hardware de consumo: con 4,98 GB en Q4_K_M, cabe en GPUs de consumo con 8 GB o mas de VRAM y en equipos solo CPU, lo que lo hace adecuado para prototipos y demos sin infraestructura dedicada.
- Procesamiento de texto en entornos sin conexion: al ser un fichero GGUF autocontenido, se puede usar en estaciones de trabajo aisladas para tareas de redaccion, resumen o clasificacion en noruego.
- Servicio local con API compatible: mediante `llama-server` se puede exponer un endpoint HTTP en el puerto 8080 y consumirlo desde aplicaciones internas, aprovechando la etiqueta `endpoints_compatible`.
- Experimentacion academica con modelos nordicos: investigadores que quieran comparar el comportamiento de una base Gemma 4 ajustada al noruego pueden usar esta cuantizacion para pruebas rapidas antes de pasar al modelo completo.
- Evaluacion de calidad de cuantizacion: sirve para medir la perdida de calidad de Q4_K_M frente al modelo base en tareas de noruego, con un coste de almacenamiento de unos 5 GB.
- Base para pipelines de generacion de texto por lotes: en CPU con AVX-512 o AMX, como indica el autor para el Xeon Gold 6542Y, se puede procesar texto en servidores sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es cualitativa: el prompt "Hva er hovedstaden i Norge?" devuelve "Hovedstaden i Norge er Oslo." con la build b107-218c576 de llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB para el fichero Q4_K_M, mas overhead del contexto; con `-c 8192` conviene reservar algo mas de margen.
- GPU recomendadas: no disponible de forma explicita; por tamano, encaja en GPUs de consumo con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070) y en GPUs profesionales tipo A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, con al menos 8 GB de VRAM para el modelo y contexto moderado.
- Opciones de despliegue: llama.cpp (probado con la build b107-218c576), `llama-server` con `--host 0.0.0.0 --port 8080`; otras opciones como Ollama, vLLM o TGI no estan documentadas para este repo.
- Latencia y throughput estimados: no disponible. El autor recomienda usar el numero de nucleos fisicos en `-t` y compilar con `-DGGML_NATIVE=ON` en Intel Xeon Gold 6542Y para habilitar AVX-512 y AMX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| rasmusjs/borealis2-e4b-q4_k_m | 8.189.157.930 | no disponible | GGUF Q4_K_M | nb-license-1.0 | Cuantizacion de texto de Borealis 2 E4B; probado en llama.cpp |
| NbAiLab/borealis2-e4b-preview | no disponible | no disponible | safetensors (modelo base) | nb-license-1.0 | Modelo original, incluye modalidad de imagen segun el autor |
| Gemma 4 E4B (upstream) | no disponible | no disponible | no disponible | no disponible | Arquitectura de referencia citada en la model card |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Es una version preview del modelo base, por lo que su calidad y estabilidad pueden cambiar en futuras publicaciones.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original; no se han publicado mediciones de esa perdida.
- La cuantizacion es solo de texto: la entrada de imagen requiere un fichero mmproj del repositorio original, que no se incluye aqui.
- La licencia nb-license-1.0 es una adaptacion de Apache 2.0 con restricciones basadas en el uso; es imprescindible revisar el texto de la licencia antes de un uso comercial.
- El modelo esta orientado al noruego; el rendimiento en castellano u otros idiomas no esta documentado.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no aporta benchmarks; conviene validar el comportamiento en el caso de uso concreto antes de producción.
- La fecha de creacion del repo (2026-12-08) y la build de llama.cpp citada deben verificarse contra el estado actual del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/rasmusjs/borealis2-e4b-q4_k_m
- Modelo base: https://huggingface.co/NbAiLab/borealis2-e4b-preview
- Licencia del modelo base: https://huggingface.co/NbAiLab/borealis2-e4b-preview/blob/main/LICENSE
