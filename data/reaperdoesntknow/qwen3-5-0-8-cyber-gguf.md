# reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF

## Resumen

Qwen3.5-0.8-Cyber-GGUF es una distribucion cuantizada en formato GGUF del modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario reaperdoesntknow dentro de su coleccion "CIx cybersecurity models". El repositorio no entrena un modelo nuevo: empaqueta el modelo original de Qwen en una escalera de cuantizaciones (BF16, Q8_0, Q6_K, Q4_K_M y Q2_K_L) pensada para inferencia local en llama.cpp y Ollama, e incluye ademas un artefacto de proyector multimodal (mmproj) en BF16.

El modelo base es un transformer denso de aproximadamente 752 millones de parametros (dato real de safetensors), lo que lo situa en la gama "edge": cabe en CPU, en GPUs de consumo modestas y en dispositivos con poca memoria. La etiqueta "Cyber" del nombre debe interpretarse como el nombre de la variante del repositorio; la propia model card advierte que no se documenta el dataset de ajuste fino ni se publican resultados de evaluacion, por lo que no hay evidencia de una especializacion verificada en ciberseguridad.

Su relevancia practica es la de un modelo pequeno y ligero, con licencia Apache-2.0, util para prototipado reproducible, comparacion de niveles de cuantizacion y experimentacion local con la familia Qwen3.5. La longitud de contexto, los idiomas soportados y los detalles de entrenamiento no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5); detalles no disponibles |
| Parametros totales | 752.393.024 (segun safetensors del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, Q2_K_L; proyector BF16 (mmproj) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

Variantes incluidas en el repositorio:

| Variante | Tamano aproximado | Uso practico |
|---|---:|---|
| BF16 | 1,52 GB | Referencia de maxima fidelidad |
| Q8_0 | 812 MB | Inferencia local de alta calidad |
| Q6_K | 630 MB | Opcion de alta calidad mas pequena |
| Q4_K_M | 529 MB | Punto de partida recomendado calidad/tamano |
| Q2_K_L | 484 MB | Huella minima; mayor perdida de calidad |
| BF16-mmproj | 207 MB | Artefacto de proyector multimodal (ver caveat) |

## Arquitectura y entrenamiento

El repositorio es una conversion a GGUF del modelo Qwen/Qwen3.5-0.8B, realizada con herramientas de Unsloth y llama.cpp segun registra la model card. El modelo base es un transformer denso de unos 752 millones de parametros; no se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni innovaciones especificas de la arquitectura Qwen3.5 en la informacion proporcionada.

No se documenta el dataset de ajuste fino, el numero de tokens de entrenamiento, la composicion de los datos ni si hubo etapas de RLHF o DPO. La model card indica explicitamente que la receta de entrenamiento no esta publicada en los ficheros revisados y que la etiqueta "Cyber" no debe leerse como una afirmacion de capacidad verificada. La unica transformacion documentada es la cuantizacion a distintos niveles, que reduce el uso de memoria a costa de posibles cambios en la calidad de salida.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: text-generation).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.5-0.8B, sin evaluacion publicada en este repositorio.
- Soporte multimodal potencial: el repositorio incluye un proyector BF16 (mmproj) y la configuracion incluye componentes de vision, pero la model card advierte que no se ha validado el camino multimodal de extremo a extremo.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` en el repositorio.
- Compatibilidad con llama.cpp y Ollama, incluyendo plantillas de chat via `--jinja`.
- Tool calling, function calling y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (idiomas no declarados).

## Casos de uso

- Prototipado en CPU: ejecutar la variante Q4_K_M (529 MB) con llama.cpp en portatiles sin GPU para validar flujos conversacionales antes de escalar a modelos mayores.
- Despliegue en dispositivos edge: usar Q2_K_L (484 MB) en entornos con memoria muy limitada, como Raspberry Pi o contenedores pequenos, aceptando la perdida de calidad asociada.
- Comparacion reproducible de cuantizaciones: la escalera BF16, Q8_0, Q6_K, Q4_K_M y Q2_K_L permite medir el impacto de cada nivel sobre las mismas prompts y tareas.
- Asistente conversacional local de bajo coste: integracion via Ollama (`ollama run hf.co/...:Q4_K_M`) para tareas de chat sin dependencia de la nube.
- Evaluacion de la familia Qwen3.5: servir como referencia ligera para estudiar el comportamiento del modelo base antes de invertir en variantes de mayor tamano.
- Pruebas de pipelines con plantillas Jinja: validar el formateo de chat y la integracion en herramientas que consumen endpoints compatibles con OpenAI.
- Experimentacion multimodal preliminar: probar el proyector mmproj en local, verificando primero que la ruta de entrada de imagen funciona correctamente en esta release.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el repositorio no incluye resultados de evaluacion ni lineas base de comparacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para Q2_K_L, 0,6 GB para Q4_K_M, 0,7 GB para Q6_K, 0,9 GB para Q8_0 y 1,7 GB para BF16, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo es viable en GTX 1050 Ti, GTX 1650, RTX 3050 y superiores. En A100/H100 el modelo queda sobredimensionado para la GPU y el cuello de botella sera la CPU o el ancho de banda.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer modernas, e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama, y cualquier runtime compatible con GGUF. vLLM y TGI no estan documentados para este repositorio.
- Latencia y throughput estimados: no disponibles; dependeran fuertemente del hardware y del nivel de cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Qwen3.5-0.8-Cyber-GGUF (este) | 752 M | No disponible | Apache-2.0 | GGUF | Cuantizaciones multiples, proyector mmproj incluido |
| Qwen/Qwen3.5-0.8B (base) | 752 M | No disponible | Apache-2.0 | Safetensors | Modelo original sin cuantizar |
| Alternativas de ~1B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para comparar rendimiento con modelos de la misma categoria; la model card no publica evaluaciones.

## Limitaciones y advertencias

- La etiqueta "Cyber" no implica una especializacion verificada en ciberseguridad; el autor lo advierte explicitamente.
- No se documenta el dataset de ajuste fino ni la receta de entrenamiento.
- No hay resultados de benchmarks ni comparaciones publicadas.
- La cuantizacion reduce memoria pero puede degradar la calidad; Q2_K_L es la variante con mayor riesgo de perdida.
- La ruta multimodal no esta validada de extremo a extremo pese a incluirse el artefacto mmproj.
- Riesgo de alucinacion, sesgos y salidas incorrectas, incompletas o inseguras, inherente a modelos pequenos.
- No debe usarse como fuente autoritativa para decisiones de seguridad, legales, medicas u operativas.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los terminos del modelo base Qwen3.5-0.8B.
- Longitud de contexto e idiomas no declarados: verificar antes de usarlo en produccion con textos largos o idiomas distintos del ingles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Coleccion CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
