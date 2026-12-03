# oldcard-lab/LFM3-1.7B-Kepler-GGUF

## Resumen
LFM3-1.7B-Kepler-GGUF es una familia de cuantizaciones GGUF del modelo LiquidAI/LFM3-1.7B, publicada por oldcard-lab. No se trata de un modelo nuevo, sino de una derivación cuantizada pensada específicamente para ejecutar el modelo base de Liquid AI en GPUs antiguas con soporte limitado de CUDA, concretamente tarjetas Kepler (GTX 650 Ti, GTX 680) sobre CUDA 10.2. El autor mantiene un fork propio de llama.cpp adaptado a esa arquitectura.

El modelo base cuenta con 1.728.801.600 parámetros (aproximadamente 1,7 mil millones) y pertenece a la familia LFM3 de Liquid AI, orientada a generación de texto conversacional. Esta derivación incluye dos ficheros: uno en cuantización Q3_K_M con mezcla de Q4_K en embeddings y cabeza de salida, y otro en IQ3_XXS con tensores de atención (query, key, output) también en IQ3_XXS para ejercitar los kernels específicos de Kepler.

La relevancia de esta ficha es acotada: su interés principal reside en demostrar que es posible ejecutar un modelo de 1,7B en GPUs con 1-2 GB de VRAM mediante cuantizaciones agresivas y un build de llama.cpp adaptado. No aporta mejoras de calidad respecto al modelo original; su valor es de compatibilidad e ingeniería de despliegue en hardware legacy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; esta ficha es una cuantizacion GGUF) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M (con Q4_K en embeddings y output head) e IQ3_XXS (con atencion Q/K/O en IQ3_XXS) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada; el repositorio solo describe el proceso de cuantizacion. El autor indica que partio del fichero BF16 GGUF oficial de Liquid AI (LiquidAI/LFM3-1.7B-GGUF) y aplico una matriz de importancia (imatrix) para generar las cuantizaciones. Los dos ficheros resultantes usan Q4_K para los tensores de embeddings de tokens y de la cabeza de salida, mientras que el resto de tensores sigue el esquema Q3_K_M o IQ3_XXS segun la variante.

La innovacion tecnica destacable no esta en el entrenamiento (no se realizo ningun ajuste adicional) sino en el soporte de ejecucion: el autor mantiene un fork de llama.cpp con kernels para CUDA 10.2 orientados a la arquitectura Kepler, y documenta resultados de validacion en GTX 650 Ti (1 GB) y GTX 680 (2 GB), tanto en Linux como en Windows 11. En la GTX 650 Ti con Windows 11, el fichero Q3_K_M solo cabe usando perfiles de memoria que reparten la carga entre dos procesos sobre la misma tarjeta, mientras que el IQ3_XXS paso con la configuracion por defecto.

## Capacidades
- Generacion de texto conversacional, segun el pipeline declarado (text-generation) y la etiqueta "conversational".
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Ejecucion en llama.cpp mediante los binarios del fork del autor.
- No hay informacion sobre soporte de tool calling, function calling, agentes, vision, audio, modo thinking ni capacidades multilingues en la documentacion disponible.
- No se documentan capacidades de razonamiento, codigo o matematicas mas alla de las inherentes al modelo base, que no se detallan en esta ficha.

## Casos de uso
- Despliegue en hardware legacy: ejecutar un modelo de 1,7B en GPUs Kepler como GTX 650 Ti o GTX 680, que no reciben soporte en las versiones modernas de CUDA. El fork de llama.cpp y las cuantizaciones IQ3_XXS permiten inferencia funcional en 1-2 GB de VRAM.
- Pruebas de humo y validacion de kernels: el fichero IQ3_XXS fuerza los tensores de atencion a IQ3_XXS precisamente para ejercitar esos kernels en Kepler, lo que lo hace util para verificar builds personalizados de llama.cpp.
- Laboratorios de docencia e investigacion con presupuesto de hardware minimo: permite experimentar con generacion de texto conversacional en equipos antiguos sin necesidad de GPU moderna.
- Prototipado offline en entornos aislados: al ser GGUF y ejecutarse con llama.cpp, puede desplegarse sin dependencias de servicios en la nube en maquinas con recursos muy limitados.
- Benchmarking de cuantizaciones: comparar Q3_K_M frente a IQ3_XXS en la misma tarjeta para medir impacto de calidad y velocidad en hardware restringido.
- Integracion en pipelines de CI para validacion de modelos: el autor documenta una "release gate" con pruebas en Linux y Windows 11, replicable como parte de un proceso de control de calidad de cuantizaciones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor enlaza resultados de rendimiento de ejecucion (RESULTS.md) en su repositorio, pero no se incluyen cifras en la documentacion proporcionada.

## Requisitos de hardware
- VRAM estimada: los ficheros ocupan 847.315.712 bytes (Q3_K_M) y 718.561.536 bytes (IQ3_XXS), aproximadamente 0,85 GB y 0,72 GB en disco; el consumo en VRAM depende del contexto y de los buffers de llama.cpp.
- GPU validadas por el autor: GTX 650 Ti (1 GB) y GTX 680 (2 GB), ambas con CUDA 10.2.
- En GTX 650 Ti con Windows 11, el Q3_K_M requiere perfiles de memoria que reparten la carga en dos procesos; el IQ3_XXS funciona con ajustes por defecto.
- En GTX 680, ambos ficheros pasan la validacion completa en Linux y Windows 11 con ajustes por defecto.
- Opciones de despliegue: llama.cpp mediante el fork oldcard-lab/llama-cuda102. No se documenta compatibilidad con vLLM, Ollama o TGI.
- Parametros de ejecucion de referencia del autor: `-ngl 99 -fa off -c 1024 -ub 32 -n 32 --temp 0` para la prueba de humo en GTX 650 Ti.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Kepler-GGUF (esta ficha) | 1,73B | no disponible | LFM Open License v1.0 | GGUF (Q3_K_M, IQ3_XXS) | Optimizado para Kepler/CUDA 10.2 |
| LiquidAI/LFM3-1.7B (base) | 1,73B | no disponible | LFM Open License v1.0 | safetensors / BF16 GGUF | Modelo original de Liquid AI |
| Otras cuantizaciones GGUF de LFM3-1.7B | 1,73B | no disponible | LFM Open License v1.0 | GGUF | No disponibles en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la documentacion proporcionada.

## Limitaciones y advertencias
- La licencia LFM Open License v1.0 incluye limites de uso comercial; es necesario revisar el fichero LICENSE incluido antes de cualquier despliegue en produccion.
- Las cuantizaciones Q3_K_M e IQ3_XXS son agresivas y degradan la calidad respecto al BF16 original; no se han publicado evaluaciones de esa perdida.
- El soporte esta limitado a GPUs Kepler mediante un fork no oficial de llama.cpp; no hay garantia de mantenimiento ni de compatibilidad con otras versiones.
- En GTX 650 Ti con Windows 11, el Q3_K_M exige perfiles de memoria con dos procesos, lo que anade complejidad operativa.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- No hay informacion sobre tool calling, agentes ni modo thinking; no debe asumirse su disponibilidad.
- El repositorio tiene 0 likes y 1224 descargas en el momento de la consulta; es un proyecto de nicho sin validacion comunitaria amplia.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/oldcard-lab/LFM3-1.7B-Kepler-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUF BF16 de origen: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/blob/b3f2ae5d73cd3c91bf40e8ba752c648aa05dffdf/LFM3-1.7B-BF16.gguf
- Fork de llama.cpp con soporte CUDA 10.2: https://github.com/oldcard-lab/llama-cuda102
- Resultados de benchmarks de ejecucion: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/RESULTS.md
- Perfiles de memoria para Windows: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/WINDOWS-PROFILES.md
