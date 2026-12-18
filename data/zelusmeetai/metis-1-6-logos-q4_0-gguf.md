# zelusmeetai/Metis-1.6-Logos-Q4_0-GGUF

## Resumen

Metis-1.6-Logos-Q4_0-GGUF es una cuantización en formato GGUF del modelo Lernex/Metis-1.6-Logos, publicada por el usuario zelusmeetai. Se trata de una versión "pura Q4_0": todos los pesos cuantizables del modelo se han convertido a bloques Q4_0, a diferencia de las GGUFs habituales que mezclan tipos de cuantización (Q4_K_M, Q6_K, etc.). El objetivo declarado es satisfacer los requisitos del backend Qualcomm Hexagon (NPU) de llama.cpp y de las pruebas de GPU del autor, que necesitan pesos en bloques Q4_0 homogéneos.

El modelo base tiene aproximadamente 10.225 millones de parámetros según los metadatos del Hub, con un tamaño de repositorio de 5,8 GB para el archivo GGUF. La cuantización se generó con `llama-quantize` de la release b13368 de llama.cpp a partir del archivo Q4_K_M del repositorio oficial Lernex/Metis-1.6-Logos-GGUF, usando las opciones `--allow-requantize --pure`. La licencia declarada es Apache-2.0.

Su relevancia es práctica más que algorítmica: permite ejecutar el modelo en dispositivos con NPU Qualcomm Hexagon o en pipelines de llama.cpp que exigen un formato de bloque Q4_0 uniforme, algo que las cuantizaciones mixtas estándar no garantizan.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 10.225.187.963 (~10,2 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_0 puro (todos los bloques cuantizables en Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único `Metis-1.6-Logos-Q4_0.gguf`, 5.790.635.968 bytes) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base en la documentación proporcionada. Los únicos datos técnicos disponibles son los del proceso de cuantización: el archivo se derivó de `Metis-1.6-Logos-Q4_K_M.gguf` (SHA-256 `be591f90c46a550c7331f176cf612b656aa64d9294f0bb11246abffd30ecda67`) mediante `llama-quantize --allow-requantize --pure`, lo que implica una recuantización de los bloques Q4_K_M a Q4_0 puro. El archivo resultante tiene SHA-256 `d9043904f33e320d6805f7f92f83e2526abb1f84f9e7b440bea679a9ac132c97`.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF, DPO, etc.). Tampoco se documentan innovaciones técnicas específicas del modelo base.

## Capacidades

- Generación de texto conversacional (la etiqueta del Hub indica `conversational`).
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Ejecución on-device mediante llama.cpp (etiquetas `on-device`, `llama.cpp`).
- Cuantización compatible con el backend Qualcomm Hexagon (NPU) de llama.cpp.
- No se documentan capacidades de visión, audio, tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Inferencia en dispositivos con NPU Qualcomm Hexagon: el formato Q4_0 puro es requisito del backend Hexagon de llama.cpp, por lo que este archivo permite desplegar el modelo en smartphones o dispositivos embebidos con esa NPU sin necesidad de recuantizar.
- Pruebas de rendimiento en GPU con llama.cpp: el autor menciona que su "GPU self-test" necesita bloques Q4_0, de modo que este archivo sirve para validar el pipeline de inferencia en GPU con un formato homogéneo.
- Despliegue en entornos con memoria limitada: con 5,8 GB de archivo, el modelo cabe en GPUs de consumo con 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti) y en equipos con 8-16 GB de RAM para ejecución en CPU.
- Prototipado de asistentes conversacionales locales: la etiqueta `conversational` sugiere uso en chat, aunque no se documentan detalles de calidad ni de ventana de contexto.
- Integración en pipelines de CI/CD que validen cuantizaciones: al ser una recuantización reproducible con comandos documentados y hashes verificables, sirve como referencia para tests de regresión de formato GGUF.
- Evaluación comparativa de cuantizaciones: permite medir la degradación de calidad de Q4_0 puro frente a Q4_K_M del mismo modelo base en tareas de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB con Q4_0 (archivo de 5,8 GB más overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o superiores; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en modelos con 8 GB de VRAM o más (con contexto moderado).
- Opciones de despliegue: llama.cpp (incluido el backend Hexagon para NPU Qualcomm), Ollama, y servidores compatibles con GGUF; la etiqueta `endpoints_compatible` indica compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zelusmeetai/Metis-1.6-Logos-Q4_0-GGUF | ~10,2 mil millones | no disponible | Q4_0 puro | Apache-2.0 | Hugging Face (0 descargas) |
| Lernex/Metis-1.6-Logos-GGUF (Q4_K_M) | ~10,2 mil millones | no disponible | Q4_K_M mixta | Apache-2.0 | Hugging Face |
| Lernex/Metis-1.6-Logos (base) | ~10,2 mil millones | no disponible | pesos originales | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- La cuantización Q4_0 pura suele degradar más la calidad que Q4_K_M, ya que fuerza todos los bloques al mismo tipo de cuantización; no se han publicado evaluaciones que cuantifiquen esta pérdida.
- No hay información sobre sesgos, riesgo de alucinación ni idiomas soportados del modelo base.
- La longitud de contexto no está documentada.
- Aunque la licencia es Apache-2.0 (permite uso comercial), conviene verificar la licencia del modelo base Lernex/Metis-1.6-Logos antes de producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento.
- El backend Hexagon de llama.cpp tiene requisitos específicos de versión; el archivo se generó con la release b13368, por lo que versiones más antiguas pueden no ser compatibles.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/zelusmeetai/Metis-1.6-Logos-Q4_0-GGUF
- Modelo base: https://huggingface.co/Lernex/Metis-1.6-Logos
- Repositorio GGUF de origen: https://huggingface.co/Lernex/Metis-1.6-Logos-GGUF
- llama.cpp (release b13368): https://github.com/ggml-org/llama.cpp
