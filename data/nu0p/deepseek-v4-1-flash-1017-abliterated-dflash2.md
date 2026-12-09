# Nu0p/DeepSeek-V4.1-Flash-1017-Abliterated-DFlash2

## Resumen

DeepSeek-V4.1-Flash-1017-Abliterated-DFlash2 es un modelo borrador (draft model) para decodificación especulativa, publicado por el usuario Nu0p en Hugging Face. No es un modelo conversacional autonomo, sino un componente auxiliar que acelera la inferencia de su modelo objetivo, Nu0p/DeepSeek-V4.1-Flash-1017-Abliterated, y de su version en FP8. Emplea la tecnica DFlash2 de difusion por bloques, entrenada con SpecForge sobre las propias respuestas del modelo abliterated.

El modelo tiene 1.863.456.000 parametros en formato safetensors bf16 (3,7 GB en raiz, 7,5 GB de repo completo) y una arquitectura de cinco capas GQA de ventana deslizante con ancho 5120, 32 cabezas de consulta y 8 de clave-valor, dimension de cabeza 128 y ventana de 2048. Genera borradores de 8 tokens por bloque que el modelo objetivo verifica despues, por lo que no altera la salida final.

Su relevancia es doble: por un lado ilustra el flujo de trabajo de decodificacion especulativa con SpecForge y SGLang sobre modelos de gran tamano; por otro, es un experimento temprano y de escala reducida (33.795 conversaciones frente a las 1,07 millones de la receta de referencia), con una tasa de aceptacion de aproximadamente 1,0 token aceptado por bloque de 8 y una precision del primer token de 0,21. La licencia es MIT, igual que la del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (difusion por bloques) sobre transformer con 5 capas GQA de ventana deslizante |
| Parametros totales | 1.863.456.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de atencion de 2048 por capa; longitud maxima de entrenamiento 8192) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16); export canonico de SpecForge en `canonical/` |

## Arquitectura y entrenamiento

El borrador consta de cinco capas de atencion GQA con ventana deslizante de 2048, ancho 5120, 32 cabezas de consulta, 8 cabezas de clave-valor y dimension de cabeza 128, con un MLP de 17408. Trabaja con bloques de 8 tokens y un selector de candidatos de rango 256 y top 16. Lee las caracteristicas de entrada de las capas 1, 10, 19, 28 y 37 del modelo objetivo, promediadas sobre los cuatro flujos mHC, que es el mismo punto de captura que usa la cabeza DSpark del modelo y la captura DSPARK de SGLang. Utiliza el token de ruido 128799 y comparte embedding y LM head con el modelo objetivo (no almacenados en este repositorio).

El entrenamiento se realizo con SpecForge en modo DFlash2 disagregado: captura del objetivo con SGLang en 4 H200 y entrenador en otras 4 H200, 2 epocas, 2.110 pasos de optimizador con 32 muestras por paso, learning rate 5e-4 y longitud maxima de 8192. Los datos fueron 33.795 primeros turnos de usuario de ShareGPT, respondidos por el propio modelo abliterated con vLLM (la mitad con modo thinking activado), generando 15,4 millones de tokens y descartando respuestas truncadas. Se incluye un parche de una linea en `training/specforge-dflash2-dspark-capture.patch` que redirige el objetivo DFlash2 al punto de captura DSPARK de SGLang para DeepSeek-V4.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre el modelo objetivo DeepSeek-V4.1-Flash-1017-Abliterated y su version FP8.
- Prediccion de tokens en bloques de 8 con verificacion posterior por el modelo objetivo, sin alterar la salida final.
- Buen rendimiento sobre peticiones que el modelo original rechazaba, al haberse entrenado con sus propias respuestas abliterated.
- Soporte de modo thinking en la generacion de datos de entrenamiento (la mitad de las respuestas se generaron con thinking activado).
- No soporta tool calling, agentes, vision ni audio de forma nativa: es un componente de aceleracion, no un modelo de proposito general.
- Capacidades multilingues: no disponible.

## Casos de uso

- Aceleracion de inferencia en produccion: se usa como borrador en un pipeline de decodificacion especulativa con SGLang para reducir la latencia por token del modelo objetivo, aprovechando que el objetivo verifica cada token propuesto.
- Servicio de chat de alto throughput: al proponer bloques de 8 tokens, permite aumentar tokens por segundo en despliegues con vLLM o SGLang cuando la carga es alta y la latencia importa.
- Evaluacion de recetas de decodificacion especulativa: sirve como caso de estudio reproducible (configs, logs y parche incluidos en `training/`) para equipos que quieran montar su propio flujo SpecForge + SGLang.
- Investigacion sobre alineacion y abliteration: al haberse entrenado sobre respuestas del modelo abliterated, permite estudiar como se comporta la decodificacion especulativa cuando el objetivo no rechaza peticiones.
- Prototipado de bajo coste: con 1,86 mil millones de parametros y 3,7 GB en bf16, se puede cargar en una sola GPU para experimentar con el formato DFlash2 antes de escalar.
- Continuacion del entrenamiento: la carpeta `canonical/` permite seguir entrenando con SpecForge para mejorar la tasa de aceptacion con mas datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta unicamente metricas internas de entrenamiento: en los ultimos pasos, el borrador alcanzo aproximadamente 1,0 token aceptado por bloque de 8, con una precision del primer token de 0,21. No se han medido aun las aceleraciones en servicio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,7 GB en bf16 para los pesos del borrador, mas la memoria del modelo objetivo y las activaciones compartidas.
- GPU recomendadas: el entrenamiento se realizo en 8 H200 (4 para captura SGLang y 4 para el entrenador); para inferencia basta una GPU con al menos 8-10 GB libres junto al objetivo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 4090, RTX 4080 o superiores, siempre que el modelo objetivo quepa en la misma o en otra GPU.
- Opciones de despliegue: SGLang (formato convertidor en raiz, el que carga Splash) y SpecForge para entrenamiento continuado; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este borrador.
- Latencia y throughput: no disponibles; el autor indica que las aceleraciones en servicio no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Abliterated-DFlash2 | 1,86 B | ventana 2048 por capa | Borrador de decodificacion especulativa | MIT | Hugging Face |
| Modelo objetivo (DeepSeek-V4.1-Flash-1017-Abliterated) | no disponible | no disponible | Modelo generativo principal | MIT | Hugging Face |
| Borradores EAGLE / Medusa tipicos | no disponible | no disponible | Decodificacion especulativa | variable | variable |

No se dispone de datos publicos de rendimiento que permitan una comparacion cuantitativa con otros borradores de la misma categoria.

## Limitaciones y advertencias

- Entrenamiento de escala reducida: 33.795 conversaciones frente a las 1,07 millones de la receta de referencia de SpecForge (unas 30 veces menos); el autor espera solo una aceleracion modesta.
- Tasa de aceptacion baja: aproximadamente 1,0 token aceptado por bloque de 8 y precision del primer token de 0,21, lo que limita la ganancia real.
- Aceleraciones en servicio no medidas: no hay datos de latencia ni throughput en produccion.
- Dependencia estricta del modelo objetivo: comparte embedding y LM head y lee caracteristicas internas de capas concretas, por lo que no es reutilizable con otros modelos.
- Modelo abliterated: el objetivo del que depende ha sido modificado para eliminar rechazos, con los riesgos de contenido y sesgo que ello implica.
- Riesgo de alucinacion: inherente al modelo objetivo; el borrador no lo corrige, solo propone tokens que el objetivo verifica.
- Idiomas soportados: no disponibles; los datos de entrenamiento proceden de ShareGPT sin desglose linguistico.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Nu0p/DeepSeek-V4.1-Flash-1017-Abliterated-DFlash2
- Modelo base: https://huggingface.co/Nu0p/DeepSeek-V4.1-Flash-1017-Abliterated
- Version FP8 del modelo base: https://huggingface.co/Nu0p/DeepSeek-V4.1-Flash-1017-Abliterated-FP8
- SpecForge: https://github.com/sgl-project/SpecForge
