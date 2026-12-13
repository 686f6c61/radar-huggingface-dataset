# zhenglingyun/offlineocr-proofing

## Resumen

OfflineOCR spelling ranker v1 es un modelo auxiliar de ranking de sugerencias ortograficas disenado para integrarse en el editor OfflineOCR. No es un modelo de lenguaje generativo ni un transformer: es un conjunto de pesos numericos de caracteristicas hasheadas que el editor utiliza para ordenar candidatos de correccion ortografica localmente, sin conexion a red. Lo desarrolla el autor zhenglingyun y se distribuye bajo licencia Apache 2.0.

El modelo resuelve un problema acotado: dado un token supuestamente erroneo y un conjunto de candidatos generados por el editor, puntuar cada candidato para colocar primero la correccion mas plausible. La tokenizacion, la generacion de candidatos y la comparacion con el original las realiza el editor; el modelo solo aporta los pesos de ranking. El archivo `proofing-ranker-v1.bin` contiene 494.195 pesos de caracteristicas hasheadas en formato W5RANK01, con tablas separadas para 17 locales, incluidos chino simplificado y tradicional.

Es relevante por su enfoque de despliegue en el dispositivo: el repositorio ocupa 0,0 GB, no requiere GPU ni infraestructura de inferencia y funciona completamente offline. Esta pensado como componente opcional que el usuario instala desde los ajustes de correccion ortografica del editor, de forma independiente a la activacion de la propia comprobacion ortografica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de ranking por caracteristicas hasheadas (n-gramas de caracteres), sin red neuronal |
| Parametros totales | 494.195 pesos de caracteristicas hasheadas (formato W5RANK01) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera por token y candidato, no sobre secuencias) |
| Tipos de cuantizacion | no disponible (pesos ponderados por log-support cuantizado; no se documentan esquemas de cuantizacion adicionales) |
| Idiomas soportados | 17 locales: en, zh (simplificado y tradicional), ja, ko, es, fr, de, pt, it, ru, ar, hi, id, tr, vi, th |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bin` propietario (W5RANK01), acompanado de `manifest.json`, `evaluation.json` y `NOTICES.txt` |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura de transformer ni de red neuronal profunda. Se trata de un ranker estadistico basado en n-gramas de caracteres: extrae bigramas, trigramas y tetragramas de caracteres, incluidos los limites de palabra, y los proyecta mediante hashing a un espacio fijo de caracteristicas. Cada tabla de locale retiene hasta 32.768 caracteristicas repetidas, ponderadas por el logaritmo del soporte cuantizado. El editor se encarga de la tokenizacion, la generacion de candidatos y la comparacion con el texto original.

El entrenamiento partio de entradas lexicas planas filtradas de los paquetes de diccionario verificados de OfflineOCR. Se aplico minusculizacion y deduplicacion dentro de cada locale, y se reservo como conjunto de validacion las entradas cuyo primer byte del SHA-256 en UTF-8 fuera inferior a 26. En total, 1.034.717 entradas de entrenamiento contribuyeron con n-gramas de caracteres de bigrama a tetragrama, incluidos limites de palabra. No se utilizaron documentos de usuario. La validacion se realizo sobre una tarea sintetica: intercambiar el par de caracteres adyacentes central de cada palabra elegible, excluyendo palabras de menos de tres caracteres y permutaciones ya presentes en el diccionario.

## Capacidades

- Ranking de sugerencias ortograficas: puntua candidatos de correccion para que el editor muestre primero la opcion mas plausible.
- Cobertura multilingue en 17 locales, con tablas independientes por idioma, incluidos chino simplificado y tradicional.
- Funcionamiento completamente offline y en el dispositivo, sin llamadas de red ni servicios externos.
- Verificacion de integridad: el editor comprueba el archivo de pesos contra su propio `manifest.json` fijado (tamano y SHA-256) antes de usarlo.
- Integracion como componente opcional instalable desde los ajustes de correccion ortografica del editor.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.

## Casos de uso

- Correccion ortografica en el editor OfflineOCR: el modelo ordena los candidatos generados localmente para que el usuario vea primero la sugerencia mas probable, reduciendo el numero de selecciones manuales.
- Edicion en entornos sin conectividad: al ejecutarse en el dispositivo, permite ofrecer sugerencias ortograficas en equipos aislados o con politicas de red restrictivas.
- Flujos de trabajo multilingues: un mismo usuario que redacta en espanol, ingles y frances obtiene ranking especifico por locale sin instalar modelos separados.
- Despliegue en hardware modesto: al no requerir GPU ni un runtime de inferencia neuronal, puede integrarse en aplicaciones de escritorio con requisitos de recursos minimos.
- Verificacion de integridad en produccion: la comprobacion SHA-256 contra el manifiesto fijado permite validar que el archivo instalado es el esperado antes de puntuar sugerencias.
- Revision asistida con confirmacion del usuario: el modelo solo propone; el editor exige confirmacion del usuario antes de modificar el texto original, lo que encaja en flujos de revision con control humano.

## Benchmarks y rendimiento

La model card reporta un unico resultado de validacion sobre la tarea sintetica de intercambio del par de caracteres central:

| Metrica | Valor |
|---|---|
| Pares elegibles evaluados | 102.089 |
| Palabra original puntuada mas alto | 94.700 |
| Empates | 780 |
| Palabra original puntuada mas bajo | 6.609 |

Los resultados varian por locale. El autor advierte que estas cifras miden una unica tarea sintetica y que la precision, la exhaustividad y la tasa de falsas alarmas en documentos reales requieren una evaluacion separada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de modelos de lenguaje en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo no requiere GPU.
- GPU recomendadas: ninguna; se ejecuta en CPU.
- Cabe en cualquier GPU consumer y en equipos sin GPU dedicada.
- El repositorio ocupa 0,0 GB y el archivo de pesos contiene 494.195 valores, por lo que el consumo de memoria es minimo.
- Opciones de despliegue: integracion en el editor OfflineOCR; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| OfflineOCR spelling ranker v1 | Ranker n-grama hasheado | 494.195 pesos | no aplica | Apache 2.0 | Ranking ortografico offline por locale |
| Hunspell | Corrector basado en diccionario y reglas | no aplica | no aplica | LGPL/MPL/GPL | Generacion y validacion de candidatos |
| SymSpell | Corrector por distancia de edicion | no aplica | no aplica | MIT | Busqueda de candidatos por borrado |
| LanguageTool | Corrector gramatical y ortografico | no disponible | no disponible | LGPL | Reglas gramaticales y ortograficas |

La comparacion es orientativa: Hunspell y SymSpell generan candidatos mediante diccionarios y distancia de edicion, mientras que este modelo se limita a ordenar candidatos ya generados por el editor. No se dispone de datos de rendimiento comparativos publicados en la informacion disponible.

## Limitaciones y advertencias

- El modelo captura patrones ortograficos dentro de palabras; no puede determinar la intencion del usuario ni sustituir a un corrector gramatical.
- No reconoce de forma fiable todos los nombres propios.
- Los resultados de validacion provienen de una unica tarea sintetica; la precision, la exhaustividad y la tasa de falsas alarmas en documentos reales no estan evaluadas.
- El rendimiento varia por locale; no se detallan las cifras desagregadas por idioma.
- Requiere confirmacion del usuario antes de modificar el texto original; no aplica cambios automaticos.
- Depende del editor OfflineOCR para la tokenizacion, la generacion de candidatos y la comparacion con el original; no es util de forma autonoma.
- El editor verifica el archivo de pesos contra su propio manifiesto fijado; una version distinta del manifiesto puede impedir su uso.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse los avisos de las fuentes lexicas recogidos en `NOTICES.txt`.
- No se documentan sesgos especificos; al derivarse de diccionarios, puede reflejar las limitaciones de cobertura de dichas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhenglingyun/offlineocr-proofing
