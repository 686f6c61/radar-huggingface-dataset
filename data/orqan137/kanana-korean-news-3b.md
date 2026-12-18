# orqan137/Kanana-Korean-News-3B

## Resumen

Kanana-Korean-News-3B es un clasificador de titulares de noticias en coreano desarrollado por el usuario orqan137, construido sobre el modelo base kakaocorp/kanana-2-v-decide-3b-2611 de Kakao. El modelo asigna cada titular a una de las siete categorias tematicas del conjunto de datos KLUE YNAT (it_science, economy, society, life_culture, world, sports, politics), resolviendo el problema de enrutamiento automatico de noticias hacia secciones editoriales.

La aproximacion es inusual: en lugar de un fine-tuning completo, se entrenaron tres clasificadores lineales sobre 45.678 titulares con el encoder de Kanana congelado y se promediaron sus pesos para obtener un unico clasificador de 17.927 parametros. El repositorio contiene unicamente la cabeza clasificadora; los pesos del modelo base se descargan por separado.

Su relevancia practica reside en el mecanismo de revision humana integrado: el modo `--review` marca titulares ambiguos (con etiquetas candidatas por encima de un umbral calibrado de 0,339) para revision manual, lo que permite mantener una precision del 90,41 % sobre el 93 % de titulares no marcados, a costa de una cobertura del 93 % del total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Kanana congelado (base kakaocorp/kanana-2-v-decide-3b-2611) mas cabeza clasificadora lineal de 17.927 parametros |
| Parametros totales | 3B (modelo base) + 17.927 parametros de la cabeza clasificadora |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el tokenizador trunca a 1.024 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko) |
| Licencia | kanana-open-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | PyTorch (libreria pytorch); el repositorio contiene solo la cabeza, los pesos base se descargan aparte |

## Arquitectura y entrenamiento

El modelo combina un encoder transformer de 3B parametros (Kanana 2 V Decide) mantenido congelado durante el entrenamiento con una cabeza de clasificacion lineal. Se entrenaron tres clasificadores lineales independientes sobre el mismo conjunto de 45.678 titulares del dataset KLUE YNAT y se promediaron sus pesos para producir un unico clasificador de inferencia de 17.927 parametros. No se especifica en la informacion disponible si hubo tecnicas de regularizacion, validacion cruzada o ajuste de hiperparametros adicionales.

El dato de entrenamiento clave es el volumen: 45.678 titulares coreanos etiquetados en siete categorias. Los resultados reportados indican un Macro-F1 de 86,99 % en 7.707 titulares previamente evaluados (frente a 86,61 % de una version anterior) y un Macro-F1 de desarrollo de 89,49 % (frente a 89,78 %). El umbral de revision se calibro ordenando uno menos la puntuacion de la etiqueta verdadera sobre 700 titulares de calibracion separados del conjunto de desarrollo, fijando el corte en 0,6607481241226196 (correspondiente al valor 631 de la ordenacion).

## Capacidades

- Clasificacion de titulares de noticias en coreano en siete categorias: it_science, economy, society, life_culture, world, sports, politics.
- Prediccion por lotes de 1 a 256 objetos JSON (formato JSONL, maximo 65.536 bytes por linea).
- Salida con etiqueta y puntuaciones normalizadas para las siete clases.
- Modo de revision humana (`--review`) que identifica titulares ambiguos con etiquetas candidatas por encima del umbral calibrado y marca `review_required`.
- Integracion como herramienta (tool) en agentes y aplicaciones web mediante el SDK `or137`, con `Tool` y `Client`.
- API de Python (`load_classifier`) para inferencia directa.
- Inferencia en GPU CUDA o CPU (`--device cpu`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling generativo ni capacidades multilingues: es exclusivamente un clasificador de texto en coreano.

## Casos de uso

- Enrutamiento editorial automatico: el modelo clasifica titulares entrantes y los dirige a la seccion correspondiente (deportes, economia, politica, etc.) en un CMS de un medio coreano, reduciendo el trabajo manual de triaje.
- Revision humana asistida: con `--review`, los titulares ambiguos se marcan automaticamente para que un editor los revise, manteniendo una precision del 90,41 % sobre el 93 % de titulares no marcados.
- Moderacion y organizacion de agregadores de noticias: un agregador que recopila titulares de multiples fuentes coreanas puede etiquetarlos por tema antes de mostrarlos o indexarlos.
- Analisis de tendencias por seccion: clasificar un corpus historico de titulares para medir la distribucion tematica a lo largo del tiempo o por medio.
- Filtrado de contenidos en aplicaciones: un lector de noticias o un boletin puede usar las etiquetas para personalizar la seleccion de articulos por interes tematico.
- Pipeline de datos para investigacion: etiquetar automaticamente titulares de KLUE YNAT o corpus propios para construir conjuntos de datos tematicos etiquetados.
- Integracion en agentes conversacionales: mediante el SDK `or137`, el modelo se expone como herramienta que un agente puede invocar para clasificar titulares dentro de un flujo mayor (por ejemplo, un asistente de redaccion).

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 | 86,99 % | 7.707 titulares KLUE YNAT previamente evaluados (frente a 86,61 % de la version anterior) |
| Macro-F1 (desarrollo) | 89,49 % | Conjunto de desarrollo (frente a 89,78 % de la version anterior) |
| Precision tras revision | 90,41 % | 7.164 titulares no marcados (687 errores) |
| Cobertura de revision | 93 % | 7.164 de 7.707 titulares no marcados |
| Titulares marcados para revision | 543 de 7.707 | Conjunto KLUE YNAT evaluado |
| Precision conjunto completo | 87,91 % | 7.707 titulares KLUE YNAT |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base tiene 3B parametros y la cabeza clasificadora solo 17.927 parametros, por lo que el consumo dominante es el del encoder base (tipicamente varios GB en FP16/BF16, aunque no se confirma en la model card).
- GPU recomendadas: los ejemplos de la model card usan CUDA GPU; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: inferencia via `predict.py` (con `--device cuda` o `--device cpu`), API de Python (`load_classifier`), y SDK `or137` para integracion en agentes y aplicaciones web. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card indica que los lotes aceptan de 1 a 256 objetos JSON y que el redondeo por lotes puede alterar puntuaciones y etiquetas en casos limite.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-Korean-News-3B | 3B (base) + 17.927 (cabeza) | No disponible (truncado a 1.024 tokens) | Clasificacion de titulares en 7 categorias (coreano) | kanana-open-license | Hugging Face |
| Kanana-Korean-GroundedQA-3B (orqan137) | 3B (base) + cabeza | No disponible | QA con fundamento | kanana-open-license | Hugging Face |
| Kanana-Korean-RequestJSON-3B (orqan137) | 3B (base) + cabeza | No disponible | Generacion de JSON de peticiones | kanana-open-license | Hugging Face |
| Kanana-Korean-NLI-3B (orqan137) | 3B (base) + cabeza | No disponible | Inferencia de lenguaje natural | kanana-open-license | Hugging Face |
| kakaocorp/kanana-2-v-decide-3b-2611 | 3B | No disponible | Modelo base | kanana-open-license | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros clasificadores de noticias en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el modelo se entrena con KLUE YNAT, por lo que puede heredar los sesgos de ese corpus.
- Riesgo de alucinacion: no aplica directamente (es un clasificador, no un generador), pero las puntuaciones no son probabilidades de correccion calibradas y un puntuacion baja o cercana entre clases debe gestionarse con umbrales validados sobre datos propios.
- Limitaciones de contexto e idioma: solo coreano; el tokenizador trunca a 1.024 tokens y la model card recomienda mantener las entradas cortas. Los titulares largos pueden perder informacion.
- Restricciones de licencia: la licencia kanana-open-license (etiquetada como "other" en Hugging Face) debe revisarse antes de uso comercial; la model card recomienda revisar la licencia y la revision antes de ejecutar codigo.
- Caveats para produccion: la cobertura y la precision pueden variar entre editoriales y fechas; hay que validar ambos sobre ejemplos etiquetados propios. El redondeo por lotes puede cambiar puntuaciones y etiquetas en casos limite. El modelo no juzga sentimiento, postura politica ni riesgo financiero. Los pesos base se descargan por separado y el repositorio contiene solo la cabeza clasificadora. La model card advierte de revisar el codigo Python personalizado del base Kanana y las alertas de seguridad antes del despliegue.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-News-3B
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-v-decide-3b-2611
- Perfil del autor: https://huggingface.co/orqan137
- README en coreano: https://huggingface.co/orqan137/Kanana-Korean-News-3B/blob/main/README_KO.md
- Guia de integracion SDK: https://huggingface.co/orqan137/Kanana-Korean-News-3B/blob/main/sdk/README.md
- Modelos hermanos: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B, https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B, https://huggingface.co/orqan137/Kanana-Korean-NLI-3B
- Dataset KLUE: https://huggingface.co/datasets/klue/klue
