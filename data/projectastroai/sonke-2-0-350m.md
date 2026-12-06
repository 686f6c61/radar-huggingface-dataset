# ProjectAstroAI/Sonke-2.0-350M

## Resumen

Sonke-2.0-350M es un modelo de lenguaje publicado en Hugging Face por el usuario ProjectAstroAI bajo licencia Apache 2.0. Por el identificador y el tamaño declarado (350 millones de parámetros) se trata de un modelo pequeño, situado en la franja de los modelos compactos que pueden ejecutarse en hardware de consumo. No obstante, la model card publicada no contiene ninguna información técnica: no incluye descripción, arquitectura, datos de entrenamiento, idiomas ni instrucciones de uso.

La relevancia de este modelo es, a día de la consulta, muy limitada desde el punto de vista de la evaluación técnica. El repositorio registra cero descargas y cero likes, y la ficha no aporta documentación que permita verificar sus capacidades ni su procedencia. Cualquier uso en producción requeriría una evaluación empírica previa por parte del integrador.

Esta ficha se ha elaborado a partir de los únicos metadatos disponibles (identificador, autor, licencia y fecha de creación). Todos los campos que dependen de la documentación del autor se marcan como "no disponible" para no inferir datos no verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 350M (según el identificador del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No disponible. La model card únicamente contiene el bloque de metadatos de licencia (`license: apache-2.0`) y no describe la arquitectura (transformer, MoE, SSM u otra), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

Tampoco se documentan innovaciones técnicas (atención lineal, decodificación especulativa, modos de razonamiento) ni el proceso de tokenización. El tamaño de 350M que figura en el nombre del modelo es el único indicio sobre su escala, y no está corroborado por ninguna tabla de configuración publicada.

## Capacidades

- No se documenta ninguna capacidad en la model card: no hay información sobre generación de texto, razonamiento, código o matemáticas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas del repositorio está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

Dado que no existe documentación funcional ni evaluaciones publicadas, los siguientes escenarios son hipótesis de uso razonables para un modelo de 350M, no aplicaciones verificadas. Deben validarse con pruebas propias antes de cualquier despliegue.

- Prototipado rápido en local: un modelo de 350M puede cargarse en una GPU de consumo o incluso en CPU para experimentar con pipelines de generación de texto sin coste de API, siempre que se valide primero su calidad real.
- Clasificación y etiquetado de texto: los modelos pequeños se emplean habitualmente como base para fine-tuning en tareas de clasificación (sentimiento, categorización de tickets); requiere ajuste supervisado con datos propios.
- Extracción de información estructurada: uso como extractor de campos en documentos simples tras fine-tuning, con validación de salida mediante esquemas.
- Generación de texto auxiliar en entornos con recursos limitados: borradores cortos o respuestas plantilla en dispositivos edge, donde el tamaño del modelo es el factor determinante.
- Filtrado y preprocesado en pipelines de datos: tareas de reescritura, normalización o deduplicación semántica a gran escala donde el coste por token importa más que la calidad máxima.
- Base para investigación educativa: estudio de comportamientos de modelos pequeños (sesgos, degradación con contexto largo) en entornos académicos con presupuesto reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no confirmada por el autor; para un modelo de 350M, una estimación orientativa en FP16 sería de aproximadamente 0,7 GB de pesos más overhead de activaciones y caché KV, y en cuantización de 4 bits alrededor de 0,2-0,3 GB. Son cálculos teóricos, no datos publicados.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos 4-8 GB de VRAM podría albergarlo en la práctica.
- GPU de consumo: previsiblemente sí (RTX 3060, RTX 4060 y superiores), aunque no hay confirmación del autor ni formatos de pesos publicados.
- Opciones de despliegue: no disponible. Sin pesos en formato GGUF ni safetensors documentados, no puede confirmarse la compatibilidad con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No es posible establecer una comparativa fiable: no hay benchmarks ni especificaciones publicadas de Sonke-2.0-350M, y el repositorio no indica arquitectura ni tokenizador. Cualquier comparación con modelos de la franja 300-500M (por ejemplo, variantes pequeñas de Qwen, SmolLM o Gemma) sería especulativa y no se incluye.

| Modelo | Parametros | Contexto | Licencia | Documentacion |
|---|---|---|---|---|
| Sonke-2.0-350M | 350M (según nombre) | no disponible | Apache 2.0 | Prácticamente inexistente |
| Alternativas de la misma franja | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia total de documentación: la model card no describe arquitectura, datos, idiomas ni uso previsto, lo que impide auditar el modelo.
- Procedencia de los datos de entrenamiento desconocida: no puede descartarse la inclusión de datos con derechos de autor o de baja calidad.
- Riesgo de alucinación: no evaluado; en modelos de este tamaño la tasa de errores factuales suele ser elevada, pero no hay mediciones publicadas.
- Sesgos: no documentados ni evaluados.
- Idiomas: el campo de idiomas del repositorio está vacío; no hay garantía de soporte del castellano ni de ningún otro idioma.
- Licencia: Apache 2.0 permite uso comercial y modificación, pero al no conocerse la procedencia de los datos, el integrador asume el riesgo legal de su uso en producción.
- Repositorio sin tracción: cero descargas y cero likes en la fecha de consulta, sin comunidad que haya validado el modelo.
- Sin formatos de pesos publicados: no puede confirmarse que los pesos sean descargables ni en qué formato.

## Enlaces

- Hugging Face: https://huggingface.co/ProjectAstroAI/Sonke-2.0-350M
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
