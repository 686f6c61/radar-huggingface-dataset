# RicPini/RicPini

## Resumen

La ficha corresponde al repositorio de Hugging Face `RicPini/RicPini`, publicado por el autor Riccardo Pini. La informacion disponible no describe un modelo de lenguaje con pesos entrenados, sino una pagina de perfil de investigador que documenta el Fractal Graph Rewriting Framework (FGRF), un conjunto de herramientas de analisis espectral, topologico y termodinamico para inspeccionar modelos transformer en CPU.

El contenido de la model card enumera tres preprints (V3, V4 y V5) con sus DOI de Figshare y repositorios de GitHub asociados, centrados en la extraccion de metricas como la entropia del espectro al cuadrado, la complejidad topologica de dos picos y una puerta termodinamica de Landauer como detector de anomalias en tiempo de ejecucion. No se proporcionan parametros, arquitectura, contexto, licencia ni idiomas del repositorio.

Por tanto, esta ficha documenta un repositorio de investigacion y no un modelo desplegable: no hay evidencia de pesos, tokenizador ni pipeline de inferencia, y los campos tecnicos que normalmente se rellenan con especificaciones del modelo aparecen como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no describe un modelo; referencia transformers como GPT-2-medium, Qwen2.5-0.5B y SmolLM2-360M analizados por FGRF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura de un modelo en este repositorio. La model card describe el Fractal Graph Rewriting Framework (FGRF), una suite de sondeo espectral, topologico y termodinamico dependiente de escala para modelos transformer, disenada para ejecutarse en CPU estandar sin clusters de GPU.

Segun la documentacion, la version V5 extiende FGRF a proyecciones de salida de atencion dinamicas (`o_proj`), extrayendo entropia del espectro al cuadrado ($H_\sigma$), complejidad topologica de dos picos $C(k)$ y una puerta de Landauer escalada como detector de anomalias en tiempo de ejecucion. La version V4 evalua $C(k)$ en 20 escalas espaciadas logaritmicamente sobre `GPT-2-medium`, `Qwen2.5-0.5B` y `SmolLM2-360M`, aislando firmas de rigidez espectral entre matrices entrenadas y no entrenadas por familia arquitectonica. La version V3 introduce estimadores desaturados para complejidad topologica $C$, exponente de interdependencia $I$ y dimension de Hausdorff por participation-ratio $D$, junto con una lectura de puerta termodinamica. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de RLHF o DPO.

## Capacidades

- No se describen capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision para este repositorio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues.
- La funcionalidad descrita se limita a analisis estructural de modelos transformer mediante metricas espectrales y topologicas (FGRF).

## Casos de uso

- Inspeccion estructural de modelos transformer en CPU: utilizar FGRF para extraer metricas como $H_\sigma$, $C(k)$, $I$ y $D$ sobre matrices de pesos de modelos como GPT-2-medium, Qwen2.5-0.5B o SmolLM2-360M sin requerir GPU.
- Deteccion de anomalias en tiempo de ejecucion: emplear la puerta termodinamica de Landauer descrita en V5 sobre proyecciones `o_proj` para monitorizar desviaciones en la activacion dinamica.
- Comparacion entre modelos entrenados y no entrenados: aplicar el analisis por familia de matrices de V4 para aislar firmas de rigidez espectral asociadas al entrenamiento.
- Investigacion reproducible en analisis de pesos: reproducir los experimentos de los preprints V3, V4 y V5 usando los repositorios de GitHub enlazados.
- Validacion de integridad estructural: usar los estimadores desaturados de V3 para auditar la estructura de matrices de pesos en modelos de terceros.
- Docencia e investigacion en interpretabilidad: emplear las metricas topologicas y termodinamicas como material didactico para estudiar la geometria interna de transformers en entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no contiene un modelo desplegable).
- GPU recomendadas: no aplica; la model card indica que FGRF esta disenado para ejecutarse en CPU estandar sin clusters de GPU.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: no disponible (no se documenta vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no describe un modelo de lenguaje comparable; los modelos mencionados en la model card (GPT-2-medium, Qwen2.5-0.5B, SmolLM2-360M) aparecen unicamente como objetos de analisis de FGRF, no como alternativas equivalentes.

## Limitaciones y advertencias

- El repositorio no contiene pesos, tokenizador ni pipeline de inferencia; no es un modelo utilizable para generacion de texto.
- No se especifica licencia, lo que impide determinar condiciones de uso comercial o redistribucion.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma porque no hay modelo subyacente descrito.
- Las metricas y resultados de FGRF se presentan en preprints externos (Figshare) y repositorios de GitHub; su validez depende de la revision de dichos materiales, no de la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion o validacion por terceros.
- La model card incluye enlaces a perfiles externos (GitHub, LinkedIn, AI Lounge) que deben verificarse antes de su uso como referencia.

## Enlaces

- Hugging Face: https://huggingface.co/RicPini/RicPini
- Preprint V5 (DOI): https://doi.org/10.6084/m9.figshare.34937449
- Codigo V5: https://github.com/RicPini/fgrf-dynamic-geometry
- Preprint V4 (DOI): https://doi.org/10.6084/m9.figshare.34767876
- Codigo V4: https://github.com/RicPini/family-resolved-training-effects
- Preprint V3 (DOI): https://doi.org/10.6084/m9.figshare.33440932
- Codigo V3: https://github.com/RicPini/fgrf
- GitHub del autor: https://github.com/RicPini
- LinkedIn del autor: https://www.linkedin.com/in/riccardo-pini-4b3763437
- AI Lounge: https://ai.lounge.ai/@ricpini
