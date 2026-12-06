# youshinh/syki-ghost

## Resumen

syki-ghost es un modelo de autocompletado en linea (ghost text) para japones, desarrollado por youshinh como componente especializado de la aplicacion de notas Markdown [syki](https://github.com/youshinh/syki). Se trata de un ajuste fino (finetune) del modelo base `sbintuitions/sarashina2.2-0.5b`, comprimido mediante poda estructurada de capas (de 24 a 16 capas) y recortado de vocabulario japones a 24.576 tokens. El resultado es un modelo de 416,8 millones de parametros que se distribuye unicamente en formato GGUF cuantizado a IQ3_XXS, con un tamano de fichero de 177,98 MB.

El modelo resuelve un problema muy concreto: ofrecer predicciones de texto concisas y de baja latencia en portatiles sin GPU dedicada, manteniendo todo el procesamiento en local por privacidad. En su version v4.7 esta optimizado para la redaccion de informes empresariales en japones (informes de incidencias, progreso periodico, actas de reunion, especificaciones y partes de produccion). Su salida media es de tan solo 11,4 caracteres (5,6 tokens), disenada para no interrumpir el flujo de escritura.

La relevancia actual del modelo reside en su enfoque de eficiencia extrema: consigue una latencia P50 de 61,9 ms en CPU con 6 hilos, lo que lo hace viable como autocompletado en tiempo real sin infraestructura de servidor. Es, por tanto, un ejemplo de modelo pequeno altamente especializado frente a la tendencia de modelos generalistas de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de sarashina2.2-0.5b, podado de 24 a 16 capas) |
| Parametros totales | 416.851.200 (modelo base); el GGUF IQ3_XXS ocupa 177,98 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (valor de `-c` recomendado en la model card) |
| Tipos de cuantizacion | IQ3_XXS con imatrix; existen variantes historicas v4.1 (12 capas) y v3.1 (16 capas) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp); no se distribuyen safetensors en el repo |
| Vocabulario | 24.576 tokens (recortado desde el original japones) |
| Version recomendada | v4.7 (16L + DPO) |

## Arquitectura y entrenamiento

El modelo parte de `sbintuitions/sarashina2.2-0.5b`, un transformer decoder-only de 0,5 mil millones de parametros orientado a japones. Sobre esa base se aplica una poda estructurada de capas que reduce la profundidad de 24 a 16 capas, lo que disminuye el coste computacional manteniendo la mayor parte de la capacidad representacional. Ademas, se recorta el vocabulario a 24.576 tokens especificos del japones, lo que reduce el tamano de la matriz de embeddings y acelera la inferencia.

El entrenamiento combina destilacion de conocimiento a partir de datos 100 % abiertos y sinteticos, una funcion de perdida de verosimilitud inversa (Unlikelihood Loss) para penalizar salidas indeseadas y un ajuste posterior con DPO (Direct Preference Optimization) para alinear las predicciones con el estilo conciso esperado. La cuantizacion IQ3_XXS se calibra con una matriz de importancia (imatrix), lo que preserva la calidad en un fichero de menos de 180 MB. La model card declara que tanto el entrenamiento como la destilacion y la calibracion de cuantizacion usan exclusivamente datos abiertos y sinteticos.

## Capacidades

- Prediccion de texto inline (ghost text) en japones mientras el usuario escribe, pensada para aceptarse con la tecla Tab.
- Generacion de frases cortas y concisas: salida media de 11,4 caracteres (5,6 tokens).
- Completado de estructuras de informe con saltos de linea, por ejemplo encabezados como `- 発生日時:` seguidos de `- 影響範囲:`.
- Especializacion en dominios de empresa industrial y de sistemas: informes de incidencias, progreso periodico, actas, especificaciones, partes de produccion y calidad.
- Inferencia 100 % local y offline, sin envio de datos a servidores externos.
- Compatibilidad con el endpoint `/v1/completions` de `llama-server`, lo que permite integrarlo en clientes compatibles con la API de OpenAI.
- No dispone de tool calling, capacidades de agente, vision ni audio; su alcance es estrictamente la autocompletacion de texto.

## Casos de uso

- Autocompletado en editores de notas para japones: integrado en syki mediante `llama-server` en local, el modelo sugiere la siguiente frase mientras se redacta y el usuario la acepta con Tab, sin salir de la aplicacion ni enviar datos a la nube.
- Redaccion de informes de incidencias: el modelo completa lineas estructuradas como fecha de ocurrencia, alcance del impacto o causa raiz, gracias a su entrenamiento especifico en este tipo de documentos.
- Actas de reunion y progreso periodico: predice el siguiente punto de la agenda o el estado de una tarea a partir del encabezado previo, reduciendo el tiempo de escritura repetitiva.
- Partes de produccion y calidad en entornos industriales: completa campos estandarizados de reportes de planta sin conexion, adecuado para entornos de fabrica con red restringida.
- Especificaciones tecnicas: sugiere continuaciones de listas y secciones de documentos de especificacion, manteniendo un formato consistente entre autores.
- Asistencia en portatiles sin GPU: al ejecutarse en CPU con 6 hilos y una latencia P50 de 61,9 ms, es apto para equipos de oficina estandar donde no hay acelerador grafico.
- Entornos con requisitos de privacidad estrictos: al ser 100 % local y con licencia MIT, puede desplegarse en maquinas aisladas para documentacion confidencial sin dependencia de proveedores externos.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a metricas internas de latencia y calidad de autocompletado, no a benchmarks academicos estandar:

| Metrica | Resultado (v4.7, 16L+DPO) |
|---|---|
| Velocidad de inferencia en CPU (6 hilos) | P50 61,9 ms |
| Tamano del fichero | 177,98 MB (IQ3_XXS) |
| Longitud media de salida | 11,4 caracteres (5,6 tokens) |
| Benchmark de informes empresariales (300 prompts) | Media 1,607 / 2,000 (64,7 % con 2 puntos, 4,0 % rotos) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el fichero IQ3_XXS de 177,98 MB cabe holgadamente en memoria RAM de cualquier equipo moderno.
- GPU recomendadas: opcional; funciona con Vulkan o CUDA mediante `-ngl 99` en llama.cpp, aunque no es necesario acelerador.
- Cabe en cualquier GPU de consumo e incluso en CPU sin GPU dedicada; el caso de uso principal son portatiles sin grafica discreta.
- Opciones de despliegue: `llama-server` de llama.cpp (endpoint `/v1/completions`), integracion nativa en syki con instalacion en un clic desde Ajustes, y cualquier cliente compatible con la API de OpenAI apuntando a `http://127.0.0.1:8082/v1/completions`.
- Parametros de produccion recomendados: `repeat_penalty: 1.05`, `maxTokens: 24`, `stop: ["\n\n"]`, `delayMs: 350`, contexto `-c 2048`.
- Latencia: P50 de 61,9 ms en CPU con 6 hilos; no se especifica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| syki-ghost v4.7 | 416,8 M (16 capas, IQ3_XXS) | 2048 | Japones | MIT | GGUF | Autocompletado ghost text japones en CPU |
| sbintuitions/sarashina2.2-0.5b (base) | ~0,5 B | no disponible | Japones | MIT | safetensors | Modelo generalista japones de 0,5 B |
| Modelos de autocompletado genericos (p. ej. variantes de FIM en llama.cpp) | variable | variable | multilingue | variable | GGUF | Completado de codigo/texto sin especializacion |

La comparativa con alternativas especializadas en autocompletado japones no esta disponible en la informacion proporcionada. Frente al modelo base, syki-ghost sacrifica generalidad y cobertura de vocabulario a cambio de latencia y concision, con una licencia igualmente permisiva (MIT).

## Limitaciones y advertencias

- Modelo monoidioma: solo soporta japones; no es util para castellano ni otras lenguas.
- Alcance muy restringido: no es un modelo de chat, razonamiento general, codigo ni agentes; usarlo fuera del autocompletado producira resultados pobres.
- Riesgo de alucinacion: como todo modelo generativo, puede producir continuaciones incorrectas o incoherentes; se recomienda validacion humana.
- La poda de capas y el recorte de vocabulario implican una perdida de capacidad respecto al modelo base, especialmente en dominios no cubiertos por el entrenamiento.
- La calidad esta optimizada para informes empresariales industriales y de sistemas; otros estilos de escritura pueden degradar la precision.
- Requiere guardas de bucle y truncacion (incluidas en syki) para evitar repeticiones; la model card recomienda `repeat_penalty` y `stop` especificos.
- Licencia MIT: permite uso comercial, pero el autor declara que el entrenamiento usa datos abiertos y sinteticos; conviene verificar el fichero LICENSE del repo antes de un despliegue comercial.
- Solo se distribuyen pesos GGUF cuantizados a IQ3_XXS; no hay versiones de mayor precision en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youshinh/syki-ghost
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-0.5b
- Repositorio de syki: https://github.com/youshinh/syki
- Descarga directa del GGUF recomendado: https://huggingface.co/youshinh/syki-ghost/resolve/main/syki-ghost-v4.7-IQ3_XXS.gguf
- Video de presentacion (EN): https://youtu.be/EKQ3n2gvK8s
- Video de presentacion (JA): https://youtu.be/Oflt-sd5Lps
- Ultima version de syki: https://github.com/youshinh/syki/releases/latest
