# xavier188/Qwen4-35BA3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es una redistribucion en formato GGUF del modelo multimodal Qwen4-35B-A3B, publicada por el usuario xavier188 en Hugging Face. El modelo base pertenece a la familia Qwen4 de Alibaba y emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce de forma notable el coste computacional frente a un modelo denso del mismo tamano. La variante aqui descrita se ha reempaquetado para su uso con llama.cpp y LM Studio, e incluye un proyector multimodal (`mmproj`) para tareas de imagen-texto a texto.

El proposito principal de esta publicacion es ofrecer una version "uncensored" del modelo, es decir, con las capas de rechazo reducidas: el autor reporta una tasa de rechazo medida del 2,5 % en todas las cuantizaciones incluidas. Es relevante ahora porque permite ejecutar localmente un modelo multimodal de 35B con requisitos de VRAM propios de un modelo mucho menor, gracias a su naturaleza MoE, y porque los archivos GGUF publicados cubren desde Q2_K hasta Q8_0, adaptandose a hardware muy diverso.

La informacion disponible procede unicamente de la model card y los metadatos del Hub; no se han publicado datos detallados de arquitectura interna, composicion del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer multimodal (según modelo base) |
| Parametros totales | 35.000 millones (nombre del modelo); 56.376.690.560 segun metadatos de pesos del Hub |
| Parametros activos | Aproximadamente 3.000 millones (A3B en el nombre del modelo) |
| Longitud de contexto | No disponible (los ejemplos de la model card usan `-c 8192`) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye `mmproj` en f16 para vision |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un modelo de mezcla de expertos de la familia Qwen4. La nomenclatura "35B-A3B" indica 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, un patron habitual en MoE que permite obtener calidad cercana a un modelo denso grande con un coste de inferencia mucho menor. El pipeline declarado es `image-text-to-text`, lo que confirma que el modelo soporta entrada de imagenes ademas de texto; para ello se distribuye un archivo `mmproj` en f16 que actua como proyector visual y se empareja con cualquiera de las cuantizaciones del modelo de lenguaje.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF o DPO, ni sobre innovaciones tecnicas concretas del modelo base. La unica modificacion documentada respecto al modelo original es el ajuste "uncensored", que reduce las negativas a responder; el autor indica una tasa de rechazo del 2,5 % medida para cada variante, aunque advierte de que los resultados pueden variar segun el prompt, los ajustes y la aplicacion.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno.
- Comprension de imagenes: el pipeline `image-text-to-text` y el archivo `mmproj` permiten subir imagenes y hacer preguntas sobre ellas.
- Razonamiento y generacion de codigo (el autor advierte de que en Q3_K_M el codigo y el razonamiento largo son mas debiles que en Q4).
- Uso mediante API compatible con OpenAI a traves de `llama-server` en `/v1`, lo que facilita integrarlo en aplicaciones existentes.
- Compatibilidad con llama.cpp, LM Studio y cualquier frontal que consuma GGUF.
- Modo "uncensored" con tasa de rechazo reportada del 2,5 %.
- No se documenta soporte explicito de tool calling, agentes, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente local de chat multimodal: el modelo puede ejecutarse en un equipo con GPU consumer usando Q4_K_M y el `mmproj` para responder preguntas sobre capturas, diagramas o fotos, sin enviar datos a la nube.
- Analisis de documentos con imagenes: subir una captura de una tabla o un grafico y pedir extraccion o resumen de la informacion; adecuado por su pipeline image-text-to-text y su contexto configurable (los ejemplos usan 8192 tokens).
- Prototipado de aplicaciones con API OpenAI-compatible: levantar `llama-server` en `http://127.0.0.1:8080/v1` y conectar clientes que ya hablan el protocolo de OpenAI, util para pruebas de integracion sin coste de API.
- Generacion de codigo en local: con Q4_K_M o superior, el modelo puede asistir en tareas de programacion dentro de editores o scripts; el autor recomienda evitar Q3_K_M para codigo por la perdida de calidad.
- Investigacion sobre comportamiento de modelos sin capas de rechazo: util para estudiar sesgos, seguridad y robustez de respuestas en entornos controlados, dado que el autor reporta una tasa de rechazo del 2,5 %.
- Despliegue en estaciones de trabajo con VRAM limitada: las variantes Q2_K y Q3_K_M permiten cargar el modelo en GPUs con poca memoria, a costa de una caida de calidad perceptible, segun la propia model card.
- Chat por navegador en red local: `llama-server` expone una interfaz web en el puerto 8080 donde se pueden subir imagenes y conversar, adecuado para demos internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la tasa de rechazo del 2,5 % para cada variante incluida.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta en la informacion proporcionada. Como referencia, el autor indica que Q2_K es la opcion "para VRAM muy ajustada" y que Q3_K_M es el nivel de baja VRAM, mientras que Q8_0 es la opcion de mayor calidad para hardware capaz.
- GPU recomendadas: no se especifican modelos concretos en la model card. Los ejemplos de linea de comandos usan `-ngl 999`, es decir, descarga completa de capas en GPU.
- Cabe en GPU consumer: si, segun la propia model card, que ofrece niveles desde Q2_K hasta Q8_0 precisamente para adaptarse al hardware del usuario; no se indica que GPU consumer concreta soporta cada nivel.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio, y cualquier cliente compatible con endpoints OpenAI (`/v1`).
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 277,9 GB, al contener todas las cuantizaciones y el `mmproj`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 35B totales / ~3B activos | No disponible | Apache-2.0 | GGUF + mmproj | Version uncensored, tasa de rechazo 2,5 % |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos | No disponible | Apache-2.0 | No disponible | Modelo original de Alibaba, sin ajuste uncensored |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se han identificado en la informacion proporcionada |

## Limitaciones y advertencias

- El ajuste "uncensored" reduce las negativas a responder, lo que aumenta el riesgo de generar contenido inapropiado o danino; debe usarse con supervision y filtros adicionales en produccion.
- Riesgo de alucinacion propio de los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Idioma: la model card solo declara ingles (`en`); el rendimiento en castellano no esta documentado.
- Longitud de contexto: no se especifica la ventana maxima del modelo; los ejemplos usan 8192 tokens, pero no se confirma si es el limite real.
- Calidad variable segun cuantizacion: el autor advierte de caida notable en Q2_K y de menor rendimiento en codigo y razonamiento largo en Q3_K_M.
- Los metadatos del Hub indican 56,4 mil millones de parametros en los pesos, frente a los 35B que sugiere el nombre; conviene verificar el modelo base antes de asumir el tamano.
- Licencia Apache-2.0 permite uso comercial, pero la modificacion uncensored no ha sido auditada por el autor original del modelo base.
- No hay informacion sobre tool calling, agentes ni modo de razonamiento extendido, por lo que no deben asumirse en produccion.
- El repositorio ocupa 277,9 GB; descargar solo el archivo de cuantizacion y el `mmproj` necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xavier188/Qwen4-35BA3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Archivo Q4_K_M: https://huggingface.co/xavier188/Qwen4-35BA3B-Uncensored/resolve/main/Qwen4-35B-A3B-Q4_K_M-Uncensored-X188.gguf
- Archivo Q8_0: https://huggingface.co/xavier188/Qwen4-35BA3B-Uncensored/resolve/main/Qwen4-35B-A3B-Q8_0-Uncensored-X188.gguf
- Proyector multimodal (mmproj): https://huggingface.co/xavier188/Qwen4-35BA3B-Uncensored/resolve/main/mmproj-Qwen4-35B-A3B-f16.gguf
