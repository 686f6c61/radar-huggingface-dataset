# Raterfy/Cyber-Frost-35B-Heretic-targets

## Resumen

Cyber-Frost-35B Heretic: abliteration targets es un repositorio de tensores intermedios publicado por Raterfy, no un modelo utilizable de forma autonoma. Contiene los pesos modificados durante un proceso de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) aplicado sobre el modelo base Blackfrost-AI/Cyber-Frost-35B, un modelo de aproximadamente 35.000 millones de parametros. El repositorio se distribuye bajo licencia Apache 2.0 y ocupa 22,2 GB en el Hub.

El proposito del repositorio es servir de fuente de datos para un notebook de construccion de GGUF: ese notebook lee los tensores cambiados desde una revision fijada con verificacion SHA-256 y los escribe en una copia del GGUF de origen, generando el modelo final Raterfy/Cyber-Frost-35B-Heretic-GGUF. Por tanto, el artefacto consumible es el GGUF derivado, mientras que este repositorio actua como capa intermedia de trazabilidad y reproducibilidad del proceso de abliteration.

La relevancia es metodologica: documenta de forma explicita que tensores se modificaron (pesos de salida de atencion, atencion lineal y expertos compartidos, ademas de proyecciones down de expertos enrutados en la primera release) e incluye el informe de Optuna y los registros de la busqueda de hiperparametros. Esto permite auditar y reproducir el proceso, algo poco habitual en publicaciones de modelos abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada del modelo base Cyber-Frost-35B; presumiblemente transformer con mezcla de expertos, no confirmado) |
| Parametros totales | no disponible (el nombre del modelo base indica 35B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica al repositorio de tensores; el GGUF derivado ofrece cuantizaciones GGUF (tipos concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | tensores intermedios (no safetensors ni GGUF utilizables de forma directa); el modelo final se distribuye en GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo desde cero: aplica abliteration sobre Blackfrost-AI/Cyber-Frost-35B. La model card menciona explicitamente pesos de salida de atencion, atencion lineal y expertos compartidos, ademas de proyecciones down de expertos enrutados, lo que sugiere una arquitectura hibrida con componentes de atencion lineal y capas de mezcla de expertos. No se detalla el numero de capas, dimensiones ocultas ni el reparto entre atencion completa y lineal.

El proceso de abliteration se apoyo en una busqueda de hiperparametros con Optuna, cuyos informes y registros se incluyen en el repositorio. La primera release (`with-experts/`) contiene `targets_original` y `targets_final` (pesos antes y despues de la abliteration) y `experts_changed` con las proyecciones down de expertos enrutados modificadas. La segunda release (`strict-v2/`) mantiene el mismo esquema sin `experts_changed` y anade las respuestas generadas durante la busqueda y el notebook de construccion de targets locales. No se especifican volumen de datos de entrenamiento, composicion del dataset ni uso de RLHF o DPO, ya que el repositorio no entrena el modelo base.

## Capacidades

- No es un modelo ejecutable: los tensores no generan texto por si mismos.
- Habilita la reconstruccion del modelo abliterated Raterfy/Cyber-Frost-35B-Heretic-GGUF mediante un notebook con verificacion SHA-256.
- Documenta los tensores modificados en atencion, atencion lineal, expertos compartidos y expertos enrutados (primera release).
- Incluye artefactos de busqueda de hiperparametros (informe y log de Optuna) para reproducibilidad.
- Permite auditar la diferencia entre pesos originales y finales (`targets_original` frente a `targets_final`).
- Las capacidades funcionales del modelo derivado (generacion, codigo, tool calling, multilingue) no estan documentadas en la informacion disponible.

## Casos de uso

- Reproduccion del GGUF abliterated: usar el notebook incluido para leer los tensores desde una revision fijada y escribir el modelo final en una copia del GGUF de origen, garantizando integridad con SHA-256.
- Auditoria de seguridad de la abliteration: comparar `targets_original` y `targets_final` para medir la magnitud y direccion de los cambios en cada capa.
- Investigacion sobre direcciones de rechazo: analizar que componentes (atencion, atencion lineal, expertos) concentran las modificaciones y correlacionarlo con el comportamiento del modelo final.
- Estudio de mezcla de expertos bajo abliteration: la release `with-experts/` permite aislar el efecto de modificar las proyecciones down de expertos enrutados frente a la release `strict-v2/`, que las excluye.
- Trazabilidad en pipelines de publicacion: integrar la verificacion SHA-256 en un sistema de build que valide que el GGUF distribuido corresponde exactamente a los tensores publicados.
- Reproduccion de la busqueda de hiperparametros: reutilizar el informe y el log de Optuna para repetir o ampliar la busqueda de direcciones de abliteration con otros objetivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio en si no requiere GPU: son tensores en disco (22,2 GB) que se procesan en el notebook de construccion.
- La construccion del GGUF requiere espacio en disco equivalente al del GGUF de origen mas el resultado; se recomienda al menos 60-80 GB libres para trabajar con copias.
- La inferencia del modelo derivado (35B) queda fuera del alcance de esta ficha; como referencia orientativa de orden de magnitud, un modelo denso de 35B en FP16 requiere unos 70 GB de VRAM, y en cuantizaciones de 4 bits alrededor de 20-22 GB, aunque no se confirman los tipos de cuantizacion del GGUF publicado.
- Opciones de despliegue del modelo derivado: llama.cpp y Ollama por el formato GGUF; vLLM y TGI solo si se dispone de pesos en safetensors, no disponibles aqui.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Raterfy/Cyber-Frost-35B-Heretic-targets | no disponible (base 35B) | no disponible | tensores intermedios | Apache 2.0 | Repositorio auxiliar, no ejecutable |
| Raterfy/Cyber-Frost-35B-Heretic-GGUF | no disponible (base 35B) | no disponible | GGUF | no disponible | Modelo final consumible derivado de este repositorio |
| Blackfrost-AI/Cyber-Frost-35B | no disponible (35B) | no disponible | no disponible | no disponible | Modelo base sin abliteration |

No se dispone de datos de rendimiento ni de otros modelos abliterated comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo utilizable: la propia model card indica que los tensores no funcionan por si solos; intentar cargarlos como modelo fallara.
- La abliteration elimina direcciones de rechazo y puede degradar la seguridad del modelo derivado, aumentando la probabilidad de generar contenido danino o no filtrado.
- Riesgo de degradacion de capacidades: la modificacion de pesos de atencion y expertos puede reducir calidad en razonamiento, codigo o instruction following; no hay benchmarks que lo cuantifiquen.
- Sin datos de idiomas, contexto ni composicion de entrenamiento del modelo base en esta informacion.
- La licencia Apache 2.0 del repositorio no garantiza que el modelo base o el GGUF derivado tengan la misma licencia; conviene verificar las condiciones de Blackfrost-AI/Cyber-Frost-35B antes de uso comercial.
- Dependencia de revision fijada: el notebook espera una revision concreta con SHA-256; cambios en el repositorio pueden romper la reproducibilidad si no se fija la revision.
- Diferencias entre releases: `strict-v2/` omite `experts_changed`, por lo que los resultados de build pueden diferir de la primera release.
- Sin pipeline declarado ni descargas registradas en el momento de la consulta, lo que limita la validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Raterfy/Cyber-Frost-35B-Heretic-targets
- Modelo GGUF derivado: https://huggingface.co/Raterfy/Cyber-Frost-35B-Heretic-GGUF
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
