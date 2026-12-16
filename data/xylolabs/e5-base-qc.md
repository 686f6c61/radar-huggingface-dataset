# Xylolabs/e5-base-QC

## Resumen

e5-base-QC es una versión cuantizada y compilada del modelo de embeddings intfloat/e5-base, publicada por Xylolabs como proyecto comunitario independiente. No es un modelo entrenado desde cero, sino un paquete de binarios de contexto QNN (Qualcomm Neural Network) listos para ejecutarse sobre el NPU Hexagon de chips Qualcomm, concretamente en formato W8A16 (pesos a 8 bits, activaciones a 16 bits).

El problema que resuelve es la ejecución eficiente de un encoder de embeddings denso en dispositivos edge con NPUs Qualcomm, evitando la necesidad de portar el modelo a ONNX y compilarlo manualmente para el SDK QNN. El modelo base es un BERT de 12 capas con pooling de media, salida de 768 dimensiones y secuencia de 256 tokens, orientado a extracción de características en inglés.

Su relevancia radica en el auge de la IA en el borde (edge AI): poder calcular embeddings localmente en smartphones o dispositivos IoT con Qualcomm permite hacer búsqueda semántica, RAG local o deduplicación sin depender de la nube. El repositorio incluye además scripts de benchmark y un medidor de paridad numérica frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder denso de 12 capas para embeddings (modelo base intfloat/e5-base) |
| Parametros totales | no disponible (el binario compilado ocupa 126,6 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len fijo en la compilacion) |
| Tipos de cuantizacion | W8A16 (pesos a 8 bits, activaciones a 16 bits) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN (onnxruntime-qnn); tamano del repositorio 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de e5-base de intfloat: un encoder BERT estandar de 12 capas con dimension oculta de 768, que produce embeddings densos mediante pooling de media sobre la salida del ultimo encoder, con una longitud de secuencia fija de 256 tokens. Xylolabs no modifica la arquitectura ni el entrenamiento: toma el checkpoint original en el commit b533fe4636f4 y lo compila para el NPU Hexagon de Qualcomm mediante el flujo ONNX Runtime con el backend QNN, aplicando cuantizacion de pesos a 8 bits manteniendo las activaciones en 16 bits (W8A16).

No hay informacion sobre datos de entrenamiento adicionales ni procesos de ajuste (RLHF/DPO), dado que se trata de una cuantizacion post-entrenamiento del modelo original. La innovacion destacable es la distribucion de binarios de contexto QNN precompilados junto con scripts de ejecucion y benchmark para onnxruntime-qnn, lo que simplifica el despliegue en hardware Qualcomm.

## Capacidades

- Extraccion de caracteristicas (feature extraction) mediante embeddings densos de 768 dimensiones con pooling de media.
- Generacion de embeddings de frases y textos en ingles, aptos para busqueda semantica, agrupamiento y similitud coseno.
- Ejecucion nativa en NPU Hexagon de Qualcomm mediante binarios QNN precompilados, sin necesidad de compilar el modelo localmente.
- Script de benchmark integrado para medir latencia y throughput en el dispositivo.
- Medicion de paridad numerica frente al modelo original (similitud coseno de 0,9912 en el caso publicado).
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling: es un encoder de embeddings puro.

## Casos de uso

- Busqueda semantica en dispositivo: calcular embeddings de consultas y documentos localmente en un smartphone con Snapdragon y NPU Hexagon, permitiendo busqueda en bibliotecas de documentos sin conexion ni envio de datos a la nube.
- RAG local en edge: usar el encoder para indexar chunks de documentos en una base vectorial local y recuperar contexto para un LLM pequeño ejecutado tambien en el dispositivo.
- Deduplicacion y agrupamiento de textos: comparar similitud coseno entre embeddings para detectar duplicados o agrupar mensajes, notas o tickets en aplicaciones moviles.
- Clasificacion zero-shot ligera: codificar etiquetas candidatas y textos de entrada, y decidir por similitud coseno sin entrenar un clasificador especifico.
- Filtrado previo en pipelines de IA: usar el encoder como etapa de recuperacion rapida (70,25 ms por embedding en un QCS6490) antes de pasar candidatos a un modelo mas pesado.
- Sistemas de recomendacion en edge: emparejar perfiles o contenidos mediante similitud de embeddings calculada directamente en el NPU del terminal.

## Benchmarks y rendimiento

Datos medidos por Xylolabs en un QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (seq=256) | QCS6490 DragonWing | W8A16 | 126,6 MB | 70,25 ms (14,23 embeddings/s) | cos 0,9912 |

La paridad se expresa como similitud coseno entre los embeddings cuantizados y los del modelo original: 0,9912 indica una degradacion numerica muy reducida. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, etc.) en la informacion disponible, algo esperable al tratarse de un encoder de embeddings.

## Requisitos de hardware

- Destino principal: NPUs Qualcomm Hexagon (HTP), con binarios compilados para Hexagon HTP v68; verificado en QCS6490 DragonWing.
- El binario del encoder ocupa 126,6 MB, por lo que cabe sin problemas en la memoria de cualquier SoC Qualcomm moderno con soporte QNN.
- No hay datos publicados sobre VRAM/GPU para inferencia en GPU Nvidia; el paquete esta orientado a NPU Qualcomm, no a GPU de escritorio.
- Despliegue mediante onnxruntime y onnxruntime-qnn: instalar `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers` y `huggingface-hub`, descargar el repositorio con `hf download` y ejecutar el script incluido.
- Rendimiento medido: 70,25 ms por embedding (14,23 embeddings/s) con secuencia de 256 tokens en modo burst; el script admite `--bench --iters 30` para reproducir la medicion.
- Para el modelo base sin cuantizar (intfloat/e5-base, unos 440 MB en fp32) basta una CPU o GPU modesta, pero esa via no es el objetivo de este repositorio.

## Comparativa con modelos similares

| Modelo | Arquitectura | Dimension | Contexto | Formato | Licencia |
|---|---|---|---|---|---|
| Xylolabs/e5-base-QC | BERT 12 capas (W8A16, QNN) | 768 | 256 tokens | Binarios QNN para Hexagon | MIT |
| intfloat/e5-base (base) | BERT 12 capas (fp32) | 768 | 512 tokens | safetensors/PyTorch | MIT |
| Xylolabs (otros modelos QC, p. ej. BGE-M3 QC) | Encoders cuantizados QNN para Hexagon | no disponible | no disponible | Binarios QNN | no disponible |

La diferencia clave frente al e5-base original es el formato de distribucion y el hardware objetivo: la version QC esta compilada para NPU Hexagon con precision W8A16 y secuencia fija de 256 tokens, sacrificando longitud de contexto a cambio de latencia baja y eficiencia energetica en dispositivos Qualcomm.

## Limitaciones y advertencias

- Solo ingles: el modelo base e5-base esta orientado a ingles, y la model card declara unicamente ese idioma; no esperar rendimiento multilingue.
- Longitud de secuencia fija de 256 tokens, frente a los 512 del modelo original: textos mas largos deben truncarse o trocearse.
- Binarios precompilados para Hexagon HTP v68: pueden no funcionar en generaciones de NPU Hexagon distintas sin recompilacion; no hay soporte documentado para CPU, GPU Nvidia o Apple Silicon en este repositorio.
- Ligera degradacion numerica por la cuantizacion W8A16 (paridad cos 0,9912), que en la practica es despreciable pero conviene validar en el caso de uso concreto.
- Descargas y likes en el momento de la ficha son cero: proyecto muy reciente y de comunidad, sin historial de adopcion verificado.
- Proyecto independiente no afiliado a Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Licencia MIT: sin restricciones para uso comercial, heredada del modelo base intfloat/e5-base.
- Al ser un encoder, no genera texto ni razona; cualquier pipeline que requiera generacion debe combinarlo con un LLM aparte.
- Riesgo de alucinacion no aplicable al no tratarse de un modelo generativo, aunque los embeddings pueden presentar errores de similitud en textos fuera de dominio.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/Xylolabs/e5-base-QC
- Modelo base: https://huggingface.co/intfloat/e5-base (commit b533fe4636f4: https://huggingface.co/intfloat/e5-base/tree/b533fe4636f4)
- Benchmarks detallados del repositorio: BENCHMARKS.md en el propio repositorio (enlace relativo en la model card)
- Aviso legal: NOTICE en el repositorio
- Repositorio de referencia de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
