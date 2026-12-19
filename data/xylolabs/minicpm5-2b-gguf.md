# Xylolabs/MiniCPM5-2B-GGUF

## Resumen

MiniCPM5-2B-GGUF es la version cuantizada en formato GGUF del modelo MiniCPM5-2B de OpenBMB, publicada por Xylolabs. Se trata de un transformer denso de 2.516.756.480 parametros (aproximadamente 2,5B) disenado para despliegue local y en dispositivos con recursos limitados, segun la model card del autor original. La cuantizacion se ha realizado con matriz de importancia (imatrix) y esta pensada para su uso con llama.cpp (version b12847 o superior).

El modelo base, MiniCPM5-2B, es el segundo de la serie MiniCPM5 tras MiniCPM5-1B, y segun su model card alcanza rendimiento SOTA dentro de su categoria de 2B en codigo, matematicas, comprension de contexto largo, uso de herramientas y tareas agenticas, manteniendose competitivo frente a modelos de 4B. El repositorio GGUF ofrece 15 variantes de cuantizacion, desde Q8_0 hasta Q2_K, con metricas de fidelidad (KL respecto a BF16) publicadas para cada una.

Su relevancia actual radica en que permite ejecutar un modelo de 2,5B con contexto de 32768 tokens en hardware de consumo, con licencia Apache 2.0 y compatibilidad con el ecosistema llama.cpp, lo que facilita su integracion en aplicaciones locales, edge y entornos con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso |
| Parametros totales | 2.516.756.480 (~2,5B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32768 tokens (segun ejemplo de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q5_K_S, MIX-Q4_K_M, MIX-IQ4_NL, MIX-Q4_K_S, MIX-Q4_0, MIX-IQ4_XS, MIX-Q3_K_L, MIX-Q3_K_M, MIX-IQ3_M, MIX-IQ3_S, MIX-Q3_K_S, MIX-Q2_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en safetensors, no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 2,5B parametros, descrito en la model card como una ampliacion de la misma receta de entrenamiento empleada en MiniCPM5-1B, orientada a despliegue local y en dispositivos. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La contribucion especifica de este repositorio es la cuantizacion GGUF con matriz de importancia (imatrix), realizada por Xylolabs a partir del checkpoint `42433e90dad9` de openbmb/MiniCPM5-2B. La model card publica metricas de fidelidad por cuantizacion: KL media ponderada entre WikiText-2, chat y texto reservado, comparada con BF16, junto con una metrica de "key answers" (4/6 en la mayoria de variantes, 5/6 en MIX-IQ3_M). Las variantes por debajo de 4,5 bits por peso se marcan como recomendadas solo para uso con memoria limitada.

## Capacidades

- Generacion de texto y razonamiento conversacional (tag `conversational` en el Hub).
- Codigo y matematicas: la model card del modelo base destaca ventajas frente a modelos de tamano comparable en estas areas.
- Comprension de contexto largo: ventana de hasta 32768 tokens segun el ejemplo de ejecucion.
- Uso de herramientas (tool use) y tareas agenticas, segun la model card del modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada (la model card original esta en ingles y chino, pero no se especifica la cobertura de idiomas del modelo).
- Compatibilidad con endpoints: el repo incluye el tag `endpoints_compatible`.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente local en portatil o escritorio: con la variante MIX-Q4_K_M (1,56 GB) el modelo cabe en GPU de consumo de 4-8 GB de VRAM y puede ejecutarse con llama.cpp para tareas de chat y redaccion sin conexion.
- Generacion de codigo en entornos sin nube: el modelo base destaca en codigo segun su model card, y la cuantizacion Q5_K_M o Q6_K ofrece un equilibrio razonable de fidelidad (KL 0,0106 y 0,0042) para autocompletado y explicacion de codigo en IDE locales.
- Procesamiento de documentos largos: con 32768 tokens de contexto puede resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada, siempre que la VRAM disponible permita la KV cache.
- Agentes y automatizacion de flujos: el soporte de tool use y tareas agenticas del modelo base permite construir pipelines de llamadas a funciones en entornos locales o edge, por ejemplo para consultar APIs internas.
- Prototipado rapido de aplicaciones de IA: al ser un GGUF compatible con llama.cpp, Ollama y servidores compatibles con OpenAI, sirve para validar prompts y flujos antes de escalar a modelos mayores.
- Despliegue en dispositivos con memoria limitada: las variantes IQ3_M, Q3_K_S y Q2_K (entre 1,04 y 1,22 GB) permiten ejecutar el modelo en equipos con poca RAM o VRAM, aceptando mayor perdida de fidelidad (KL de 0,12 a 0,31).
- Educacion e investigacion: la licencia Apache 2.0 y el tamano reducido facilitan su uso en laboratorios docentes para estudiar cuantizacion y evaluacion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente metricas de fidelidad de cuantizacion respecto a BF16:

| Cuantizacion | Tamano (bytes) | KL media | Key answers |
|---|---|---|---|
| Q8_0 (stock) | 2.679.709.600 | 0,001273 | 4/6 |
| MIX-Q6_K | 2.070.183.840 | 0,004240 | 4/6 |
| MIX-Q5_K_M | 1.808.043.936 | 0,010614 | 4/6 |
| MIX-Q5_K_S | 1.771.474.848 | 0,012008 | 4/6 |
| MIX-Q4_K_M | 1.561.284.512 | 0,026337 | 4/6 |
| MIX-IQ4_NL | 1.500.934.048 | 0,032991 | 4/6 |
| MIX-Q4_K_S | 1.496.678.048 | 0,042862 | 4/6 |
| MIX-Q4_0 | 1.488.125.856 | 0,042905 | 4/6 |
| MIX-IQ4_XS | 1.433.337.760 | 0,053595 | 4/6 |
| MIX-Q3_K_L | 1.378.959.264 | 0,067112 | 4/6 |
| MIX-Q3_K_M | 1.291.407.264 | 0,077293 | 4/6 |
| MIX-IQ3_M | 1.224.158.880 | 0,120155 | 5/6 |
| MIX-IQ3_S | 1.194.176.160 | 0,132580 | 4/6 |
| MIX-Q3_K_S | 1.191.620.512 | 0,134763 | 4/6 |
| MIX-Q2_K | 1.039.921.056 | 0,310792 | 4/6 |

La model card indica que la KL media pondera por igual WikiText-2, chat y texto reservado, y que las respuestas se evaluan por coincidencia de respuesta clave. El repositorio incluye ademas BENCHMARKS.md y accuracy-by-size.csv con comparativas top-1 frente a modelos rivales, no disponibles en el texto extraido.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB para Q4_K_M, 1,8 GB para Q5_K_M, 2,1 GB para Q6_K y 2,7 GB para Q8_0, solo para los pesos; hay que sumar la KV cache para el contexto elegido (hasta 32768 tokens).
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cualquier GPU con 4-8 GB de VRAM es suficiente para cuantizaciones Q4-Q5, y 8-12 GB para Q8_0 con contexto largo.
- GPU de consumo: cabe en RTX 3060, RTX 4060, RTX 4070 y superiores; tambien en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp (b12847 o superior, segun la model card), con soporte de `-ngl 99` para descarga completa en GPU; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. No se mencionan vLLM, TGI ni Ollama de forma explicita.
- Latencia y throughput estimados: no disponible.
- Parametros de ejecucion recomendados en la model card: `llama-cli -m MiniCPM5-2B-MIX-Q4_K_M.gguf -c 32768 -ngl 99 --min-p 0`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-GGUF (Xylolabs) | ~2,5B | 32768 tokens | Apache 2.0 | GGUF (15 cuantizaciones) | Hugging Face |
| MiniCPM5-2B (OpenBMB) | ~2,5B | no disponible | Apache 2.0 | safetensors | Hugging Face |
| MiniCPM5-1B (OpenBMB) | ~1B | no disponible | no disponible | no disponible | Hugging Face |
| Modelos de 4B de la comparativa de la model card | ~4B | no disponible | no disponible | no disponible | no disponible |

La model card del modelo base afirma que MiniCPM5-2B es competitivo con modelos de 4B y SOTA en su categoria de 2B, pero no se incluyen los nombres ni las cifras concretas de los rivales en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta de forma especifica; como todo modelo de 2,5B, la probabilidad de errores factuales es mayor que en modelos de mayor tamano, aunque no hay datos que lo cuantifiquen.
- Contexto e idioma: la ventana de 32768 tokens requiere memoria adicional para la KV cache; los idiomas soportados no estan disponibles, aunque la model card original se publica en ingles y chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; Xylolabs indica que solo convirtio y cuantizo el checkpoint (ver NOTICE).
- Caveat de cuantizacion: las variantes por debajo de 4,5 bits por peso (Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S y Q2_K) estan marcadas para uso con memoria limitada y presentan KL medias entre 0,067 y 0,311, con perdida notable de fidelidad respecto a BF16.
- Version de llama.cpp: se requiere b12847 o superior; versiones anteriores pueden no cargar correctamente los archivos.
- El parametro `--min-p 0` aparece en el ejemplo de ejecucion; conviene respetarlo o ajustarlo con cuidado segun la tarea.
- El repositorio ocupa 29,2 GB en total por incluir las 15 cuantizaciones; no es necesario descargarlo completo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- MiniCPM Wiki (chino): https://openbmb.cn/docs/
- Repositorio GitHub de MiniCPM: https://github.com/OpenBMB/MiniCPM
- UltraData: https://ultradata.openbmb.cn/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-2B-Demo
- README en chino del modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/blob/main/README-cn.md
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
