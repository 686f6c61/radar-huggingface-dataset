# pb09204048/Qwen4-35B-A3B-3layer-TPU

## Resumen

Qwen4-35B-A3B-3layer-TPU es un checkpoint no oficial y reducido en profundidad de Qwen/Qwen4-35B-A3B, publicado por el usuario pb09204048. Se trata de una copia de solo tres capas del decodificador original (los IDs de capa 0, 1 y 3 del modelo fuente, remapeados a 0, 1 y 2), creada específicamente para pruebas de integración de software sobre aceleradores TPU. El autor advierte explícitamente de que saltar capas destruye el cómputo entrenado y que la salida será de baja calidad.

El modelo conserva la arquitectura MoE del original, con cuatro flujos residuales, atención lineal sin y con PLE, y atención completa con indexador disperso. Los tensores retenidos mantienen sus valores, anchuras, expertos y formatos de almacenamiento originales, mientras que las capas auxiliares de predicción del siguiente token fueron omitidas. El repositorio ocupa 49,1 GB y los metadatos del Hub reportan 24.517.738.387 parámetros en los pesos completos.

Su relevancia es puramente de ingeniería: sirve como fixture reproducible para validar runtimes, pipelines de CI y compatibilidad de formatos con arquitecturas Qwen4 MoE, no como modelo desplegable. No debe utilizarse para comparativas de calidad de inferencia ni en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal y atencion completa con indexador disperso; checkpoint reducido a 3 capas |
| Parametros totales | 24.517.738.387 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen4-35B-A3B, un modelo MoE de la familia Qwen4. La arquitectura original combina cuatro flujos residuales con atención lineal (sin y con PLE) y atención completa con un indexador disperso para seleccionar tokens relevantes. En esta copia se han conservado únicamente las capas del decodificador con IDs [0, 1, 3] del modelo fuente, remapeadas en orden a [0, 1, 2] con numeración base cero. Se actualizaron la profundidad del decodificador, los schedules de capas y los nombres de tensores, y se omitieron las capas auxiliares de predicción del siguiente token.

Los tensores retenidos mantienen sus valores originales, anchuras, número de expertos y formatos de almacenamiento. El archivo selection.json del repositorio fija la revisión del modelo fuente, el mapeo de capas y los hashes SHA-256. No se ha realizado ningún entrenamiento adicional ni ajuste fino: es un recorte estructural del modelo base. El autor no documenta datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO), ya que corresponden al modelo original y no se detallan aquí.

## Capacidades

- Generación de texto: nominalmente heredada de la arquitectura Qwen4, pero degradada por la eliminación de capas; el autor advierte de salidas pobres.
- Razonamiento, código y matemáticas: no evaluables en este checkpoint; la poda de profundidad invalida el cómputo entrenado.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales: el modelo fuente emplea atención lineal con PLE y atención completa con indexador disperso, pero en este recorte de 3 capas no se garantiza su funcionamiento.
- Uso previsto: pruebas de integración de software, validación de runtimes y fixtures de CI sobre TPU.

## Casos de uso

- Pruebas de integración de runtimes: cargar el checkpoint en un runtime compatible para verificar que el parser de safetensors, el mapeo de nombres de tensores y la inicialización MoE funcionan con la arquitectura qwen4_moe.
- Validación de CI reproducible: fijar la revisión del snapshot (con los hashes de selection.json) para ejecutar tests de regresión en pipelines de integración continua sin depender del modelo completo de 35B.
- Verificación de compatibilidad TPU: comprobar que las herramientas de carga y serialización manejan los formatos de almacenamiento originales en aceleradores TPU, aunque el autor aclara que la subida por sí sola no establece compatibilidad de entrenamiento ni de serving en TPU.
- Test de memoria y planificación de recursos: usar el tamaño de 49,1 GB y los 24,5B parámetros para calibrar estimaciones de VRAM/HBM en herramientas de despliegue.
- Validación de remapeo de capas: comprobar que las utilidades de inspección de modelos leen correctamente la profundidad reducida (3 capas) y los schedules actualizados.
- Pruebas de seguridad de código remoto: revisar los archivos Python upstream antes de habilitar código remoto en el runtime, tal como recomienda el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no debe usarse para comparativas de calidad de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 24,5B parámetros en precisión original (probablemente BF16/FP16) se requerirían del orden de 49 GB de memoria, coherente con el tamaño del repo (49,1 GB). En cuantización de 8 bits rondaría 25 GB y en 4 bits unos 13 GB, pero son estimaciones, no datos publicados.
- GPU recomendadas: no disponibles; el checkpoint está orientado a pruebas en TPU. Por tamaño, encajaría en A100 80GB, H100 80GB o H200 en precisión completa.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en precisión completa; solo cabría con cuantización agresiva no documentada.
- Opciones de despliegue: no se documentan; el autor indica apuntar un runtime compatible al directorio del snapshot. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; además, el modelo no es apto para evaluación de rendimiento por la poda de capas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| pb09204048/Qwen4-35B-A3B-3layer-TPU | 24,5B (pesos completos) | no disponible | apache-2.0 | Checkpoint de prueba, 3 capas, salida degradada |
| Qwen/Qwen4-35B-A3B | 35B (nominal, MoE A3B) | no disponible | no disponible en esta ficha | Modelo base oficial, uso real |
| Otros recortes de prueba de Qwen | no disponible | no disponible | no disponible | no disponible |

La única comparación significativa es con su modelo base Qwen/Qwen4-35B-A3B: este recorte conserva solo 3 capas de decodificador y omite las capas auxiliares de predicción, por lo que no es funcionalmente equivalente. No se dispone de datos de benchmarks ni de contexto para comparar rendimiento.

## Limitaciones y advertencias

- Calidad de salida: el autor advierte de que saltar capas destruye el cómputo entrenado y que la salida será pobre; no debe usarse para comparativas de calidad ni como modelo desplegado.
- No es un modelo oficial: es una copia no oficial publicada por un tercero (pb09204048), sin soporte de Qwen.
- Uso en producción: desaconsejado explícitamente por el autor.
- Compatibilidad TPU: la subida no establece compatibilidad de entrenamiento ni de serving en TPU; hay que verificar memoria del acelerador y soporte del modelo original y de la precisión.
- Código remoto: revisar los archivos Python upstream antes de permitir ejecución de código remoto.
- Idiomas y contexto: no declarados; no se puede asumir cobertura multilingüe ni ventana de contexto concreta.
- Licencia: apache-2.0 en este repo, pero los términos upstream están en el archivo LICENSE y deben revisarse; el crédito corresponde a Qwen.
- Sesgos y alucinación: no documentados; al ser un recorte sin entrenamiento adicional, no hay garantías de comportamiento.
- Metadatos incompletos: sin pipeline declarado, sin descargas ni likes, sin parámetros activos ni tipos de cuantización documentados.

## Enlaces

- Hugging Face: https://huggingface.co/pb09204048/Qwen4-35B-A3B-3layer-TPU
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión fijada del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Archivo de selección y hashes: selection.json (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
