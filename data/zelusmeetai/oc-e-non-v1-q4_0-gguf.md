# zelusmeetai/Oc-e-Non-v1-Q4_0-GGUF

## Resumen

Oc-e-Non-v1-Q4_0-GGUF es una cuantizacion en formato GGUF puro Q4_0 del modelo base p-e-w/Oc-e-Non-v1, publicada por el usuario zelusmeetai. El objetivo de esta publicacion no es un modelo nuevo, sino una version reempaquetada para que todos los pesos cuantizables mantengan el tipo Q4_0, requisito del backend Qualcomm Hexagon (NPU) de llama.cpp y de un self-test de GPU del autor.

El modelo base cuenta con 4.022.468.096 parametros (aproximadamente 4.000 millones) y el repositorio de la cuantizacion ocupa 2,3 GB, con un unico archivo GGUF de 2.269.275.872 bytes. La licencia declarada es Apache-2.0 y la libreria asociada es gguf, orientada a inferencia on-device con llama.cpp.

Su relevancia es practica: permite ejecutar un modelo de 4B en hardware de consumo y en aceleradores NPU que exigen bloques Q4_0 homogeneos, algo que las GGUFs publicadas habitualmente no garantizan al mezclar tipos de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (todos los pesos cuantizables) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base p-e-w/Oc-e-Non-v1 (no se especifica si es transformer denso, MoE, SSM o hibrido), ni el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Lo unico documentado es el proceso de cuantizacion: se parte de `p-e-w_Oc-e-Non-v1-Q4_0.gguf` del repositorio bartowski/p-e-w_Oc-e-Non-v1-GGUF (commit `9eae53a8435858340e4f25c64bf1ab798fc9227b`), y se ejecuta `llama-quantize --allow-requantize --pure` con la version b13368 de llama.cpp para forzar que todos los bloques cuantizables queden en Q4_0. El tag `imatrix` sugiere que la cuantizacion de origen pudo usar una matriz de importancia, aunque no se detalla en la model card.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` aparece en los metadatos del Hub).
- Ejecucion on-device mediante llama.cpp, incluido el backend NPU Qualcomm Hexagon.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Razonamiento, codigo, matematicas, vision, tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en dispositivos con NPU Qualcomm Hexagon: el formato Q4_0 puro es requisito del backend Hexagon de llama.cpp, por lo que esta cuantizacion permite desplegar el modelo en moviles y portatiles con Snapdragon sin conversiones adicionales.
- Prototipado local en GPU de consumo: con 2,3 GB de pesos, el modelo cabe en tarjetas de 4-8 GB de VRAM y permite probar el modelo base en un portatil antes de invertir en hardware mayor.
- Integracion en aplicaciones de chat offline: el tag `conversational` y el tamano reducido lo hacen adecuado para asistentes de escritorio o moviles sin conexion.
- Validacion de pipelines de cuantizacion: sirve como referencia reproducible (comando y SHA-256 documentados) para verificar que una requantizacion pura Q4_0 produce el archivo esperado.
- Self-test de GPU y benchmarks de llama.cpp: el autor indica que este archivo se genero para su self-test de GPU, por lo que es util como caso de prueba de kernels Q4_0.
- Despliegue en entornos con memoria limitada: al ocupar 2,3 GB en disco y requerir poca RAM/VRAM en inferencia, encaja en contenedores o dispositivos edge con presupuesto de memoria ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con Q4_0 (2,3 GB de pesos mas overhead de contexto y KV cache); el valor exacto depende de la longitud de contexto, que no esta documentada.
- GPU recomendadas: no hay recomendaciones oficiales; por tamano, cabe en RTX 3050/3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100 sin problema de memoria.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), y backends compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zelusmeetai/Oc-e-Non-v1-Q4_0-GGUF | ~4B | no disponible | GGUF Q4_0 puro | Apache-2.0 | Requantizacion pura para NPU Hexagon |
| bartowski/p-e-w_Oc-e-Non-v1-GGUF | ~4B | no disponible | GGUF (tipos mixtos) | Apache-2.0 (segun origen) | Cuantizacion de referencia del mismo base |
| p-e-w/Oc-e-Non-v1 | ~4B | no disponible | no disponible | Apache-2.0 | Modelo base original |

No se dispone de datos de rendimiento para comparar cualitativamente con alternativas de otros autores.

## Limitaciones y advertencias

- La cuantizacion Q4_0 introduce perdida de precision frente al modelo base; no se documenta la degradacion medida.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados.
- La longitud de contexto no esta documentada, lo que impide planificar cargas de trabajo con contexto largo.
- Aunque la licencia es Apache-2.0, conviene verificar que el modelo base p-e-w/Oc-e-Non-v1 la declara efectivamente, ya que esta ficha se basa en la declaracion del autor de la cuantizacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion comunitaria.
- El tag `imatrix` aparece en los metadatos pero el proceso documentado no menciona explicitamente el uso de una matriz de importancia.

## Enlaces

- Hugging Face: https://huggingface.co/zelusmeetai/Oc-e-Non-v1-Q4_0-GGUF
- Modelo base: https://huggingface.co/p-e-w/Oc-e-Non-v1
- Cuantizacion de origen: https://huggingface.co/bartowski/p-e-w_Oc-e-Non-v1-GGUF
- llama.cpp (herramienta de cuantizacion): https://github.com/ggml-org/llama.cpp
