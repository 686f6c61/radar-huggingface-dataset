# vladkens/gigaam-v4-e2e-rnnt-gguf

## Resumen

gigaam-v4-e2e-rnnt-gguf es una cuantizacion en formato GGUF del modelo de reconocimiento automatico del habla ai-sage/GigaAM-v4, desarrollado por el equipo GigaAM de Sber. Se trata de un modelo de tipo Zapformer de 236 millones de parametros con una cabeza RNN-T (transductor recurrente de redes neuronales) de extremo a extremo, orientado a la transcripcion de audio en ruso e ingles. Esta version concreta la publica el desarrollador vladkens para su uso con la herramienta wavo, derivada del ecosistema transcribe.cpp.

El modelo resuelve el problema de la transcripcion de voz a texto con salida ya formateada: el texto generado incluye puntuacion y mayusculas, y los numeros aparecen como digitos en lugar de palabras. Frente a otros ASR que requieren pasos de postprocesado para normalizar la salida, este integra esa funcion en la propia cabeza de decodificacion RNN-T.

La relevancia de esta ficha radica en que ofrece un modelo ASR compacto (239 millones de parametros, unos 255 MB en cuantizacion Q8_0) bajo licencia MIT, lo que facilita su despliegue en entornos con recursos limitados y su integracion en pipelines de transcripcion en produccion. El repositorio ocupa 0,3 GB y esta pensado para la libreria transcribe.cpp, aunque la model card advierte de que esta solo ejecuta el Zapformer una vez fusionada su pull request correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer con cabeza RNN-T (transductor) de extremo a extremo |
| Parametros totales | 239.090.433 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | ruso (ru) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo gigaam-v4-e2e-rnnt-Q8_0.gguf, 255 MB) |

## Arquitectura y entrenamiento

El modelo base es un Zapformer de Sber con 236 millones de parametros, segun indica la model card, equipado con una cabeza RNN-T de extremo a extremo. La arquitectura Zapformer es una variante de transformer orientada a tareas de audio, y la cabeza RNN-T permite la decodificacion transductora, que combina el modelado acustico con un predictor de etiquetas para emitir directamente la secuencia de texto. El resultado es una transcripcion con puntuacion, mayusculas y numeros en formato de digito sin necesidad de un paso posterior de normalizacion.

Esta publicacion concreta no aporta informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card remite a la model card original de ai-sage/GigaAM-v4 para esos detalles. La conversion se realizo con el script convert-zapformer.py de wavo, que lee los safetensors originales con numpy y cuantiza a Q8_0 con el mismo procedimiento que transcribe-quantize. El archivo resultante es byte a byte identico al de otra publicacion previa (70sh1/gigaam-v4-e2e-rnnt-gguf), generada por el convertidor prototipo del issue #279 de transcribe.cpp.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ruso e ingles.
- Transcripcion con puntuacion y mayusculas incluidas en la salida.
- Normalizacion de numeros a digitos en la transcripcion.
- Decodificacion de extremo a extremo mediante cabeza RNN-T, sin postprocesado de formato.
- Acepta cualquier formato de audio y frecuencia de muestreo a traves de wavo (segun la model card).
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento (thinking), vision ni audio generativo; es exclusivamente un modelo de entrada de audio y salida de texto.
- Capacidades multilingues limitadas a ruso e ingles.

## Casos de uso

- Transcripcion de reuniones y llamadas en ruso: el modelo genera texto con puntuacion y mayusculas directamente, lo que reduce el trabajo de postprocesado en herramientas de actas y resumenes. Su tamano de 255 MB permite ejecutarlo en servidores modestos.
- Subtitulado automatico de contenido audiovisual: al aceptar cualquier formato y frecuencia de muestreo mediante wavo, se puede integrar en pipelines que procesan videos y generan subtitulos con formato limpio.
- Atencion al cliente con analisis de llamadas: la transcripcion de conversaciones telefonicas en ruso e ingles permite alimentar sistemas de analitica y control de calidad sin depender de servicios en la nube.
- Dictado y notas de voz: aplicaciones de productividad que convierten audio en texto editable, con numeros ya en formato de digito para facilitar su uso en documentos.
- Investigacion en ASR: al ser un modelo compacto con licencia MIT y pesos GGUF, sirve como punto de partida para experimentos de cuantizacion, evaluacion y comparacion de arquitecturas Zapformer y RNN-T.
- Despliegue en dispositivos con recursos limitados: el archivo Q8_0 de 255 MB y los 239 millones de parametros permiten ejecucion en CPU o GPU de gama baja, util para prototipos y entornos embebidos.
- Procesamiento por lotes de archivos de audio: la herramienta wavo permite automatizar la transcripcion de grandes volumenes de grabaciones en ruso e ingles con un unico comando.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card original de ai-sage/GigaAM-v4 para los datos de precision y datos de entrenamiento, pero no incluye cifras en esta publicacion.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 239 millones de parametros en Q8_0 (255 MB), la huella de memoria es muy reducida; no se dispone de cifras oficiales de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU consumer moderna deberia poder alojarlo.
- Cabe en GPU consumer: si, por el reducido tamano del archivo (255 MB) y el numero de parametros.
- Opciones de despliegue: wavo (herramienta indicada en la model card) y transcribe.cpp (que solo ejecuta el Zapformer una vez fusionada su pull request #285).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| gigaam-v4-e2e-rnnt-gguf (esta ficha) | 239 M | ru, en | GGUF Q8_0 | MIT | Cuantizacion de GigaAM-v4 para wavo/transcribe.cpp |
| ai-sage/GigaAM-v4 (modelo base) | 236 M | ru, en | safetensors | MIT | Modelo original de Sber con cabeza RNN-T |
| 70sh1/gigaam-v4-e2e-rnnt-gguf | 239 M | ru, en | GGUF | MIT | Archivo byte a byte identico segun la model card |

No se dispone de informacion sobre otros modelos ASR comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ruso e ingles; no se ha validado para otros idiomas.
- Es un modelo exclusivamente ASR: no genera texto libre, no razona y no admite instrucciones.
- Riesgo de errores de transcripcion en audio con ruido, acentos marcados o vocabulario tecnico no visto en entrenamiento; la model card no detalla tasas de error.
- La model card no documenta sesgos conocidos del modelo base; se desconoce su comportamiento con determinados dialectos o registros.
- Dependencia de herramienta: transcribe.cpp solo ejecuta el Zapformer tras fusionar su pull request #285, por lo que el soporte en esa libreria puede no estar disponible todavia.
- La licencia MIT permite uso comercial, pero conviene revisar la model card del modelo base para condiciones adicionales sobre los datos de entrenamiento.
- Solo se publica una cuantizacion Q8_0; no hay variantes de menor precision ni de mayor calidad en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vladkens/gigaam-v4-e2e-rnnt-gguf
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Revision del modelo base usada: https://huggingface.co/ai-sage/GigaAM-v4/tree/180301a192bb45bc2b2ca122e0d4aab24ffe7a96
- Repositorio wavo: https://github.com/vladkens/wavo
- Script de conversion: https://github.com/vladkens/wavo/blob/main/scripts/convert-zapformer.py
- Pull request de conversion en wavo: https://github.com/vladkens/wavo/pull/123
- Issue de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/issues/279
- Pull request de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/pull/285
- Repositorio GigaAM de Sber: https://github.com/salute-developers/GigaAM
- Publicacion previa con archivo identico: https://huggingface.co/70sh1/gigaam-v4-e2e-rnnt-gguf
