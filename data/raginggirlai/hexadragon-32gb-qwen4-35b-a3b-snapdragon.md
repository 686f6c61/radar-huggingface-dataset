# RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Snapdragon

## Resumen

HexaDragon-32GB-Qwen4-35B-A3B-Snapdragon es una cuantización en formato GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario RagingGirlAI y orientada a la ejecución de un modelo MoE de gran tamano en equipos con 32 GB de memoria, en particular portatiles con procesador Qualcomm Snapdragon X. El modelo base es un Mixture of Experts de 35B de parametros (55.518.065.792 parametros totales segun los metadatos del Hub) con aproximadamente 3B activos por token, y esta cuantizado en Q4_K_M con receta `RSI-80`, derivada de un proceso de mejora recursiva aplicado sobre la variante Chiseled del mismo modelo.

El paquete se distribuye en cuatro ficheros GGUF: el modelo principal (20,5 GB), una tabla de n-gramas de 11,5 GB que se mantiene en SSD mediante `--lazy-mode on`, un proyector de vision Q8_0 (0,6 GB) y un modelo borrador MTP para decodificacion especulativa (1,1 GB). El repositorio ocupa 33,7 GB e incluye, ademas, dos variantes del motor HexaDragon (Linux/Omarchy y Windows) que aprovechan CPU, NPU y GPU de forma conjunta en Snapdragon X. La licencia es Apache 2.0, los idiomas declarados son ingles y chino, y el pipeline es image-text-to-text.

Su relevancia actual radica en que permite ejecutar un MoE multimodal de 35B con ventana de contexto configurable de hasta 32.768 tokens en hardware de consumo ARM64 sin GPU dedicada, algo poco habitual en el ecosistema llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con Multi-Token Prediction (MTP), segun etiquetas del modelo base |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | Aproximadamente 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo con `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M (modelo principal y tabla de n-gramas), Q8_0 (proyector de vision), Q4_K (modelo borrador MTP) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13489 o superior) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: de los 55.518.065.792 parametros totales, solo unos 3B se activan por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Incluye un cabezal de Multi-Token Prediction (MTP) que se ha extraido como modelo borrador (`mtp-HexaDragon-Qwen4-35B-A3B-Q4_K.gguf`) para decodificacion especulativa con `--spec-type draft-mtp`, acelerando la generacion al permitir que el modelo borrador proponga varios tokens y el modelo principal los verifique en paralelo. El componente de vision se sirve mediante un proyector multimodal separado (`mmproj-Qwen4-35B-A3B-Q8_0.gguf`).

El proceso de cuantizacion es propio de RagingGirlAI: la receta se denomina `RSI-80` (recursive self-improvement), un bucle en el que un agente de IA construye una version cuantizada, la mide y genera la siguiente iteracion. Segun la model card, esta receta se desarrollo sobre la variante Chiseled del mismo modelo y se aplico despues a Qwen4-35B-A3B, que no tuvo un proceso RSI propio porque tecnicamente es el mismo modelo; las mediciones completas se realizaron sobre Chiseled. Se menciona el uso de una matriz de importancia (imatrix) en las etiquetas. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base recibio RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comprension de imagenes mediante el proyector multimodal (`mmproj-Qwen4-35B-A3B-Q8_0.gguf`), con pipeline image-text-to-text.
- Razonamiento y codigo heredados del modelo base Qwen4-35B-A3B (capacidades no detalladas en la informacion disponible).
- Decodificacion especulativa mediante el modelo borrador MTP, que acelera la generacion.
- Inferencia en dispositivo (on-device) en equipos ARM64 con Snapdragon X, usando CPU, NPU y GPU de forma conjunta a traves del motor HexaDragon.
- Compatibilidad con llama.cpp (b13489 o superior), lo que permite integracion con el ecosistema estandar de servidores GGUF.
- La model card menciona la posibilidad de conectar agentes de programacion (OpenCode, Claude Code, Codex), aunque no se detalla soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Asistente de programacion local en portatil Snapdragon X: el modelo se ejecuta con llama-server y el modelo borrador MTP, de modo que un agente de codigo (OpenCode, Claude Code, Codex) puede conectarse a la API local y trabajar sin conexion a internet, aprovechando la ventana de 32.768 tokens para mantener el contexto del repositorio.
- Analisis de imagenes en dispositivo: con el proyector de vision Q8_0 se pueden procesar capturas de pantalla, diagramas o documentos escaneados en un portatil sin GPU dedicada, manteniendo los datos en local.
- Generacion de texto multilingue ingles-chino: util para traduccion, resumen y redaccion de documentos en ambos idiomas en entornos corporativos con requisitos de privacidad, ya que la inferencia es completamente local.
- Despliegue de un MoE de 35B en hardware de consumo: gracias a la cuantizacion Q4_K_M y a la tabla de n-gramas en SSD (`--lazy-mode on`), el modelo cabe en 32 GB de RAM, algo que un modelo denso de ese tamano no permitiria.
- Prototipado de agentes conversacionales multi-turno: la ventana de 32.768 tokens permite mantener historiales largos de conversacion en un servidor llama.cpp local, adecuado para pruebas de concepto antes de migrar a infraestructura en la nube.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye la receta RSI-80 y las mediciones asociadas, por lo que sirve como referencia para investigadores que quieran reproducir o comparar metodos de cuantizacion de MoE con imatrix y decodificacion especulativa MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones completas se realizaron sobre la variante Chiseled (`HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon`), pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 20,5 GB para el modelo principal Q4_K_M, mas 0,6 GB del proyector de vision y 1,1 GB del modelo borrador MTP. La tabla de n-gramas (11,5 GB) permanece en SSD con `--lazy-mode on`, por lo que el total en memoria ronda los 22 GB.
- Equipo objetivo: portatiles con Qualcomm Snapdragon X y 32 GB de memoria; la variante Windows se probo en un Snapdragon X2 Elite Extreme con 48 GB.
- GPU recomendadas: no disponible. El diseno aprovecha CPU, NPU y GPU integradas del SoC Snapdragon X mediante el motor HexaDragon, no GPUs dedicadas.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; al ser GGUF para llama.cpp, es tecnicamente ejecutable en cualquier plataforma soportada por llama.cpp, pero no se documentan requisitos para GPU NVIDIA o AMD.
- Opciones de despliegue: llama.cpp (b13489 o superior) mediante `llama-server`; motor HexaDragon para Linux/Omarchy (`engine-omarchy`) y Windows (`engine-windows`); el motor ToRc se menciona como alternativa recomendada para instalacion sencilla.
- Latencia y throughput: no disponible. La model card menciona que el modelo borrador MTP acelera la escritura, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HexaDragon-32GB-Qwen4-35B-A3B-Snapdragon | 55,5B totales / ~3B activos (MoE) | 32.768 tokens | Apache 2.0 | GGUF en Hugging Face, 1.464 descargas |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B-A3B (MoE) | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon | mismo modelo base, cuantizacion distinta | no disponible | Apache 2.0 | Hugging Face |
| Versiones HexaDragon de 8 GB y 16 GB | no disponible | no disponible | no disponible | Hugging Face (RagingGirlAI) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte explicitamente de que las respuestas pueden ser erroneas; el riesgo de alucinacion es el habitual en modelos cuantizados a 4 bits.
- Solo se declaran ingles y chino como idiomas soportados; el rendimiento en castellano no esta documentado.
- La cuantizacion Q4_K_M introduce perdida de precision frente al modelo base en pesos y activaciones.
- La tabla de n-gramas de 11,5 GB debe permanecer en SSD con `--lazy-mode on`; cargarla en RAM excederia los 32 GB del equipo objetivo.
- El motor HexaDragon esta indicado por el propio autor como "no recomendado para produccion"; la alternativa recomendada es ToRc.
- La receta de cuantizacion RSI-80 se valido sobre la variante Chiseled y solo se comprobo brevemente en este modelo, segun la model card.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las atribuciones del fichero NOTICE y la licencia del modelo base Qwen4-35B-A3B.
- El repositorio incluye codigo del motor (engine-omarchy, engine-windows); la model card recomienda hacer una comprobacion de seguridad de las descargas antes de instalar.
- El modelo tiene solo 1 like y 1.464 descargas en el Hub, por lo que la validacion comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Snapdragon
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Chiseled: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Repositorio del motor ToRc: https://github.com/Rendeverance/ToRc
- Omarchy (entorno Linux usado por el motor): https://omarchy.org
- Licencia Apache 2.0: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Snapdragon/blob/main/LICENSE
- Fichero NOTICE: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Snapdragon/blob/main/NOTICE
- Motor para Linux/Omarchy: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Snapdragon/tree/main/engine-omarchy
- Motor para Windows: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Snapdragon/tree/main/engine-windows
- Perfil del autor en Reddit citado en la model card: https://www.reddit.com/user/strawgodargument/
