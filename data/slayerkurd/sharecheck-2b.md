# slayerkurd/ShareCheck-2B

## Resumen

ShareCheck-2B es un modelo de clasificación de texto en inglés, hindi e hinglish desarrollado por el usuario slayerkurd, afinado mediante LoRA sobre Qwen/Qwen3.5-2B. Su tarea concreta es etiquetar cada número presente en un borrador de reclamación o queja (identificadores de pedido, importes, códigos de acceso, tickets de soporte) para decidir qué cifras deben mostrarse a cada audiencia: un post público no necesita ningún identificador, un agente de soporte verificado puede necesitar el ID del autor, y nadie debería ver códigos de inicio de sesión.

El modelo resuelve un problema de privacidad cotidiano: antes de copiar una queja en un formulario o red social, el usuario debe decidir qué números ocultar. ShareCheck funciona en local, no contacta con el comercio y solo asigna etiquetas; el código local se encarga de renderizar los números originales. La relevancia actual radica en que es un ejemplo de modelo pequeño (2B) especializado en una tarea de seguridad de datos con evaluación sintética reproducible, aunque con métricas modestas que exigen revisión humana.

El checkpoint se publica en safetensors con pesos BF16 y el adaptador LoRA ya fusionado, bajo licencia Apache 2.0, con 25 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, tipo text-generation) con adaptador LoRA fusionado |
| Parametros totales | No disponible (el recuento de parámetros del repo está sin verificar; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor indica pesos BF16 con adaptador fusionado; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en), hindi (hi) e hinglish (tag declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), librería transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5, y se afina con LoRA sobre una tarea de clasificación de números en contexto. El adaptador se fusiona en los pesos BF16 finales, de modo que la inferencia se realiza con un único checkpoint de transformers sin cargar adaptadores separados. La model card indica que el modelo solo asigna etiquetas por posición (por ejemplo, `ref` para el identificador necesario y `keep` para importes que deben conservarse); la generación libre de texto queda fuera de la evaluación.

El entrenamiento se apoya en datos sintéticos. Se mencionan tres conjuntos: 1.728 borradores originales (usados por la variante Lite), 11.088 borradores de tercera ronda (usados por el perceptrón emparejado) y un conjunto de selección de 72 borradores nuevos, más una comprobación separada con 36 mensajes originales y sus 36 copias con identificadores alterados. No se documentan número total de tokens, composición del dataset, RLHF ni DPO. La innovación destacable no es arquitectónica sino de evaluación: el autor publica comparativas contra línea base Qwen3.5-2B, reglas de palabras clave, un perceptrón emparejado y versiones anteriores (V2, V3) del propio modelo, con intervalos de confianza por remuestreo de pares.

## Capacidades

- Clasificación de números en borradores de queja en inglés, hindi e hinglish, asignando etiquetas por posición (identificador de referencia, importe a conservar, código a ocultar, etc.).
- Diferenciación de roles para las mismas cifras: un mismo número puede ser un código de inicio de sesión o un ticket de soporte según el contexto.
- Soporte multilingüe limitado a inglés, hindi e hinglish.
- Inferencia local sin llamadas remotas, con servidor loopback incluido en el código fuente.
- Plantilla de chat propia con modo de pensamiento desactivado, decodificación greedy y token permitido por posición.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Redacción de reclamaciones de reembolso: el modelo etiqueta los IDs de pedido y los importes en un borrador antes de que el usuario lo copie en un formulario, de modo que el sistema oculta los identificadores que no corresponden a la audiencia.
- Publicación de quejas en redes sociales: el modelo distingue qué números deben eliminarse de un post público (ningún ID de pedido ni código de acceso) y qué importes pueden mantenerse.
- Atención al cliente con agente verificado: el modelo identifica el ID del autor que el agente necesita para tramitar la incidencia, evitando exponer IDs de terceros (por ejemplo, el pedido de un familiar).
- Filtrado previo en formularios de soporte: integrado en una app de soporte, el modelo etiqueta los números de un mensaje entrante y la capa local decide qué mostrar u ocultar antes de enviarlo al comercio.
- Revisión de borradores en hinglish: usuarios que mezclan hindi e inglés en sus reclamaciones obtienen etiquetado específico para ese registro lingüístico, que las reglas de palabras clave no cubren bien.
- Auditoría de privacidad en pipelines de datos sintéticos: el modelo sirve como componente de etiquetado para verificar que los conjuntos de prueba no filtran identificadores entre audiencias.
- Prototipado de asistentes de privacidad en local: al ejecutarse sin conexión y con pesos BF16 de 2B, permite probar flujos de ocultación de datos en entornos sin acceso a la nube.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a pruebas sintéticas propias, no a benchmarks estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación.

Prueba de selección de 72 borradores nuevos (un número incorrecto invalida el borrador; un par solo pasa si ambos borradores pasan; las exposiciones cuentan borradores en los que aceptar todas las sugerencias revelaría al menos un número inapropiado):

| Metodo | Borradores exactos | Pares exactos | Exposiciones publicas | Exposiciones soporte |
|---|---:|---:|---:|---:|
| Qwen3.5-2B | 1/72 | 0/36 | 30 | 50 |
| Keywords | 16/72 | 6/36 | 3 | 34 |
| Matched perceptron | 33/72 | 8/36 | 2 | 18 |
| ShareCheck V2 | 33/72 | 8/36 | 10 | 23 |
| ShareCheck V3 | 56/72 | 24/36 | 1 | 9 |
| V3 con revision Lite | 28/72 | 8/36 | 0 | 6 |

Benchmark anterior sobre 192 borradores originales (comprobación de regresión, no se agrupa con la prueba nueva): Qwen3.5-2B 20/192, ShareCheck V2 116/192, ShareCheck V3 136/192.

Comprobación separada tras la selección (36 mensajes originales y 36 copias con identificadores alterados): V3 etiquetó correctamente todos los números en 30/36 originales y en ambas versiones en 29/36 pares; su recomendación cambió en 3/36 pares; hubo 2 borradores públicos y 2 de soporte con exposición potencial sobre los 72 mensajes.

La mejora de V3 frente a V2 en corrección por borrador completo es de +31,9 puntos, con intervalo del 95 % de +20,8 a +43,1 puntos tras remuestrear los 36 pares; 25 borradores mejoraron y 2 empeoraron. La regla Lite de revisión retiene las discrepancias y además retiene 44 de 166 números útiles para soporte en esta prueba.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible de forma explícita; el tamaño del repositorio es de 7,5 GB, lo que da una referencia del orden de magnitud de los pesos almacenados.
- GPU recomendadas: no disponibles en la documentación; por el tamaño de repositorio, cabría esperar ejecución en GPU de consumo con suficiente VRAM, pero el autor no publica requisitos.
- Cabe en GPU de consumo: no confirmado; el autor menciona ejecución en Kaggle y en local con Python 3.11.
- Opciones de despliegue: transformers con safetensors y `local_files_only=True`, más un servidor local loopback incluido en el código fuente (`run_local.py`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShareCheck-2B (V3) | No disponible (base 2B) | No disponible | 56/72 borradores exactos; 24/36 pares | Apache 2.0 | Hugging Face, 25 descargas |
| Qwen3.5-2B (base) | 2B (según nombre del modelo) | No disponible | 1/72 borradores exactos; 0/36 pares | No disponible en la información | Hugging Face (Qwen/Qwen3.5-2B) |
| ShareCheck V2 | No disponible (base 2B) | No disponible | 33/72 borradores exactos; 8/36 pares | Apache 2.0 | Revisión original en Hugging Face |
| Reglas de palabras clave | No aplica | No aplica | 16/72 borradores exactos; 6/36 pares | No aplica | Implementación propia del autor |
| Perceptrón emparejado | No aplica | No aplica | 33/72 borradores exactos; 8/36 pares | No aplica | Implementación propia del autor |

No se dispone de comparativas con otros modelos de clasificación de privacidad de la misma categoría.

## Limitaciones y advertencias

- Rendimiento limitado: incluso la mejor versión acierta 56 de 72 borradores y 24 de 36 pares; aceptar todas las sugerencias sin revisión causaría exposiciones incorrectas en 1 borrador público y 9 de soporte.
- La revisión humana es esencial según el propio autor; el modelo no debe usarse como única barrera de privacidad.
- Los resultados provienen de datos sintéticos con revisión asistida por IA; no se han medido resultados con clientes reales.
- La prueba de selección de 72 borradores se usó una sola vez para elegir la versión y no puede estimar de forma independiente el rendimiento tras la selección.
- El benchmark anterior de 192 borradores guió el desarrollo, por lo que es una comprobación de regresión y no una medida independiente.
- La regla Lite de revisión retiene 44 de 166 números útiles para soporte, lo que reduce la utilidad práctica en ese escenario.
- El modelo solo asigna etiquetas; no genera texto libre ni importes de reemplazo. La generación directa queda fuera de la evaluación.
- Idiomas limitados a inglés, hindi e hinglish; no se documenta soporte para castellano ni otros idiomas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la documentación; el modo de evaluación restringe la salida a etiquetas por posición.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; no se documentan restricciones adicionales.
- El recuento de parámetros del repositorio está sin verificar y el tamaño de pesos (7,5 GB) no debe usarse para inferir el número de parámetros ni la VRAM necesaria.
- La model card advierte de que el modelo no contacta con el comercio y funciona en local; cualquier integración remota queda fuera del diseño documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slayerkurd/ShareCheck-2B
- Recorrido de 90 segundos (Brief.html): https://huggingface.co/slayerkurd/ShareCheck-2B/resolve/main/Brief.html?download=true
- Revisor interactivo (ShareCheck.html): https://huggingface.co/slayerkurd/ShareCheck-2B/resolve/main/ShareCheck.html?download=true
- Inspección de pares (Progress.html): https://huggingface.co/slayerkurd/ShareCheck-2B/resolve/main/Progress.html?download=true
- Código fuente y pruebas (ShareCheck-source.zip): https://huggingface.co/slayerkurd/ShareCheck-2B/resolve/main/ShareCheck-source.zip?download=true
- Revisión original de la versión V2: https://huggingface.co/slayerkurd/ShareCheck-2B/tree/3faed51df941c8614127ed101b375af62dd07811
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
