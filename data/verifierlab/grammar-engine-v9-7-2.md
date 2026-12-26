# Verifierlab/grammar-engine-v9.7.2

## Resumen

Grammar Engine v9.7.2 es un artefacto de investigacion de correccion gramatical del ingles publicado por VerifierLab (iniciativa personal de investigacion) el 23 de diciembre de 2026. Combina una cascada determinista de reglas gramaticales con un etiquetador de secuencias neuronal basado en GRU bidireccional, pensado para funcionar de forma totalmente offline dentro de un editor HTML en JavaScript. No es un modelo compatible con Transformers ni un modelo frontera: se distribuye como un paquete de ficheros (checkpoint PyTorch, pesos cuantizados en base64, vocabulario de ediciones y runtime JavaScript) que replica el contenido del proyecto GitHub grammar-engine en el commit `fd8ae815314c2d5b5d0d442250cee44371692066`.

Segun la model card original, el etiquetador tiene 1,54 millones de parametros y un vocabulario de ediciones de 2.284 etiquetas, con pesos exportados en cuantizacion simetrica int8. En la configuracion documentada, el componente neuronal esta inactivo con umbral 1.0 porque no mejoro a la cascada de reglas en las mediciones realizadas. La relevancia actual es limitada y de caracter academico: sirve como ejemplo de arquitectura hibrida reglas + GRU cuantizado para correccion gramatical en el navegador, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada determinista de reglas gramaticales + etiquetador de secuencias GRU bidireccional |
| Parametros totales | 1,54 millones (etiquetador neuronal) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion simetrica int8 de los pesos exportados |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`gru3_best.pt`), pesos cuantizados en base64 (`engine94_weights.b64`), metadatos JSON y runtime JavaScript |

## Arquitectura y entrenamiento

El sistema es una combinacion de dos componentes. Por un lado, una cascada determinista de reglas gramaticales orientada a precision. Por otro, un etiquetador de secuencias neuronal con GRU bidireccional que predice ediciones sobre un vocabulario de 2.284 etiquetas. Los pesos del etiquetador se exportan en cuantizacion simetrica int8 y se sirven como base64 dentro del runtime JavaScript, de modo que la inferencia se ejecuta en el navegador sin conexion. En la configuracion publicada el etiquetador neuronal queda dormido con umbral 1.0, es decir, la salida efectiva proviene de la cascada de reglas.

La model card original documenta un corpus de entrenamiento con ejemplos escritos por el autor y ejemplos generados con GLM, aunque los datasets no se replican en este repositorio. El propio proyecto senala bajas puntuaciones de generalizacion externa en builds posteriores y advierte de que sus ejemplos internos no deben tratarse como validacion limpia. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Correccion de errores gramaticales en ingles mediante deteccion de ediciones (token classification).
- Aplicacion de reglas gramaticales deterministas con enfoque en precision.
- Funcionamiento completamente offline, sin llamadas a API ni dependencias de red.
- Ejecucion en navegador mediante runtime JavaScript incluido en el paquete.
- Inferencia con pesos cuantizados int8 para reducir el tamano del artefacto.
- Etiquetado de tokens sobre un vocabulario de ediciones de 2.284 clases.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Revision gramatical en editores web offline: el runtime JavaScript y las reglas se pueden integrar en un editor HTML que funcione sin conexion, util en entornos air-gapped o con requisitos de privacidad estrictos.
- Preprocesado de textos en ingles en pipelines de investigacion: la cascada de reglas puede aplicarse como paso de normalizacion antes de otras tareas de PLN, con comportamiento determinista y reproducible.
- Filtrado de errores gramaticales en corpus generados: sirve para marcar ediciones candidatas en textos producidos por otros sistemas, aprovechando el vocabulario de 2.284 etiquetas.
- Docencia y analisis de errores: al exponer las ediciones como etiquetas de token, permite inspeccionar que regla o etiqueta se activo en cada caso y usar el sistema como material didactico.
- Banco de pruebas para arquitecturas hibridas reglas + red neuronal: el repositorio incluye checkpoint, metadatos y reglas separadas, lo que facilita comparar el rendimiento de la cascada frente al etiquetador GRU.
- Prototipado de correctores ligeros en el cliente: con pesos int8 y runtime JavaScript, es viable embeber el motor en una extension de navegador o aplicacion de escritorio con requisitos minimos de recursos.
- Reproducibilidad de investigacion: los checksums SHA-256 y el commit de origen permiten verificar la procedencia del artefacto en estudios de replicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original menciona bajas puntuaciones de generalizacion externa en builds posteriores, pero no aporta cifras concretas ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el etiquetador tiene 1,54 millones de parametros en int8, por lo que el peso en memoria es del orden de pocos megabytes, aunque no se detalla el consumo real.
- GPU recomendadas: no disponible; el diseno esta orientado a ejecucion en navegador con JavaScript, sin requisito de GPU documentado.
- Cabe en GPU de consumo: si, en cualquier GPU moderna e incluso en CPU, dado el tamano del etiquetador, aunque no hay mediciones publicadas.
- Opciones de despliegue: runtime JavaScript propio (`engine94.js`) y ficheros de reglas y pesos; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grammar Engine v9.7.2 | 1,54 M (etiquetador) | No disponible | Reglas + GRU bidireccional, offline en JS | MIT | Hugging Face y GitHub |
| Alternativas de correccion gramatical en ingles | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- El etiquetador neuronal esta inactivo con umbral 1.0 en la configuracion publicada; la correccion efectiva depende solo de la cascada de reglas.
- No es un modelo compatible con Transformers ni un modelo listo para usar con pipelines estandar.
- Solo soporta ingles; no hay capacidades multilingues.
- La model card original reporta bajas puntuaciones de generalizacion externa en builds posteriores.
- Los ejemplos internos de entrenamiento no deben considerarse validacion limpia; existe riesgo de sobreajuste a los datos del autor.
- El checkpoint PyTorch (`gru3_best.pt`) no ha sido ejecutado ni inspeccionado de forma independiente; solo debe cargarse en entornos aislados y de confianza con ajustes de carga segura.
- El repositorio tiene 0 descargas y 0 likes, y el proyecto es una iniciativa personal de investigacion sin validacion comunitaria.
- La licencia MIT cubre codigo, reglas, lexicos y pesos liberados segun la model card original, pero conviene revisar las condiciones especificas por componente.
- No hay datos publicados de latencia, throughput ni consumo de memoria en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Verifierlab/grammar-engine-v9.7.2
- Repositorio GitHub: https://github.com/KalonixReal/grammar-engine
- Commit de origen: https://github.com/KalonixReal/grammar-engine/tree/fd8ae815314c2d5b5d0d442250cee44371692066/grammar-engine-v9.7.2/model
- Cuaderno de investigacion: https://kalonixreal.github.io/VerifierLab/
