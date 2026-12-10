# ReadyArt/Gemma-4-31B-IT-EXL2.5

## Resumen

Gemma-4-31B-IT-EXL2.5 es una cuantización del modelo Gemma-4-31B-IT publicada por el usuario ReadyArt en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un artefacto de pesos cuantizados en formato EXL2.5, una variante propietaria del formato EXL2 desarrollada por el mismo autor a través de un fork de exllamav2. El repositorio ocupa 84,1 GB y está etiquetado con licencia Apache 2.0, aunque la información disponible sobre el modelo base (arquitectura, contexto, idiomas) es mínima.

La relevancia de esta publicación es fundamentalmente práctica: EXL2.5 introduce mejoras de velocidad y calidad sobre EXL2 estándar manteniendo el mismo contenedor de archivo. Según la model card, incorpora un camino rápido GEMM sin ramas optimizado para Ampere y RTX 3090, con un límite de 16 filas para que la verificación MTP con batch-4 lea los pesos una sola vez, además de rotación de incoherencia Hadamard, protección de canales AWQ y redondeo guiado por Hessiano al mismo bits por peso.

El modelo está pensado para usuarios que ya trabajan con el ecosistema exllamav2 y necesitan un cuantizado de alta calidad de Gemma-4-31B-IT. Requiere obligatoriamente los forks del autor tanto de exllamav2 como de tabbyAPI, ya que no funciona con las compilaciones estándar. El número de descargas (8) y likes (0) indica que es una publicación muy reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma-4-31B-IT; cuantizacion EXL2.5) |
| Parametros totales | 31B (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL2.5 (contenedor EXL2 con mejoras opt-in por tensor: GEMM fast-path, rotacion Hadamard, AWQ, redondeo Hessiano) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL2.5 (contenedor EXL2, requiere fork de exllamav2) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Gemma-4-31B-IT en la documentación proporcionada. Por el nombre se infiere que se trata de un modelo de 31.000 millones de parámetros de la familia Gemma, pero no se confirman detalles como tipo de transformer, número de capas, dimensión oculta, cabezas de atención ni composición del dataset de entrenamiento.

La contribución técnica de esta publicación es el formato EXL2.5, definido por el autor como la siguiente generación de cuantización de su fork. Mantiene el contenedor de archivo EXL2 e incorpora mejoras opcionales por tensor en dos ejes: velocidad, mediante un GEMM fast-path sin ramas diseñado para Ampere y RTX 3090 con un tope de 16 filas que permite que la verificación MTP con batch-4 lea los pesos una sola vez; y calidad, mediante rotación de incoherencia Hadamard, protección de canales AWQ y redondeo guiado por Hessiano al mismo bits por peso. Los modelos EXL2 convencionales siguen cargándose y ejecutándose sin cambios. El autor indica que con las mediciones publicadas en su repositorio EXL25-Measurements se puede cuantizar Gemma-4-31B-IT en unos 45 minutos en una GPU Ampere o superior con 24 GB.

## Capacidades

- Generación de texto conversacional (sufijo IT en el nombre indica ajuste por instrucciones).
- Razonamiento y respuesta a prompts multi-turno, asumiendo las capacidades del modelo base Gemma-4-31B-IT.
- Capacidades específicas del modelo base (código, matemáticas, tool calling, agentes, multilingüismo) no disponibles en la información proporcionada.
- Inferencia acelerada en GPUs Ampere y posteriores gracias al GEMM fast-path del formato EXL2.5.
- Compatibilidad con decodificación especulativa MTP (multi-token prediction) según la mención al batch-4 MTP verify.

## Casos de uso

- Despliegue local de un modelo de 31B en GPU de 24 GB: el cuantizado EXL2.5 permite ejecutar Gemma-4-31B-IT en tarjetas como RTX 3090 o RTX 4090 con el fork de exllamav2, algo inviable con pesos en precisión completa.
- Servicio de inferencia con tabbyAPI: usando el fork de tabbyAPI del autor se puede exponer el modelo como API compatible con OpenAI para integrarlo en aplicaciones existentes.
- Experimentación con cuantización de alta calidad: investigadores que necesiten comparar EXL2.5 frente a EXL2 estándar pueden usar este repositorio como referencia de un cuantizado ya publicado.
- Generación de texto conversacional en local: para usuarios que priorizan privacidad y no quieren enviar datos a APIs externas, este cuantizado ofrece un asistente de 31B ejecutándose íntegramente en su hardware.
- Prototipado de pipelines de decodificación especulativa: la mención explícita a MTP verify con batch-4 sugiere que el cuantizado está optimizado para flujos con predicción multi-token, útil para evaluar latencias en producción.
- Reproducción de cuantizados propios: el autor publica mediciones en EXL25-Measurements para que otros puedan generar sus propios cuantizados de Gemma-4-31B-IT en unos 45 minutos en una GPU de 24 GB Ampere o superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 84,1 GB, aunque el tamaño en VRAM depende del bits por peso elegido en el cuantizado. El autor menciona GPUs Ampere o superiores con 24 GB como objetivo para cuantizar, lo que sugiere que el cuantizado publicado cabe en 24 GB.
- GPU recomendadas: Ampere o superior; el GEMM fast-path está optimizado explícitamente para RTX 3090 y arquitectura Ampere en general.
- Cabe en GPU de consumo: sí, según la referencia del autor a GPUs de 24 GB (RTX 3090, RTX 4090).
- Opciones de despliegue: exclusivamente el fork de exllamav2 del autor (https://github.com/Ready-Art/exllamav2-Fork) y el fork de tabbyAPI (https://github.com/Ready-Art/tabbyAPI-Fork). No funciona con exllamav2 ni tabbyAPI estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ReadyArt/Gemma-4-31B-IT-EXL2.5 | 31B | no disponible | EXL2.5 | Apache 2.0 | Requiere forks del autor |
| Gemma-4-31B-IT (original) | 31B | no disponible | safetensors (presumible) | no disponible | Modelo base sin cuantizar |
| Cuantizados EXL2 estándar de Gemma-4-31B-IT | 31B | no disponible | EXL2 | depende del publicador | Compatibles con exllamav2 estándar |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- No funciona con las compilaciones estándar de exllamav2 ni tabbyAPI; es obligatorio usar los forks del autor, lo que introduce dependencia de un repositorio de terceros y riesgo de mantenimiento.
- La model card no documenta sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base.
- El formato EXL2.5 es propietario del autor y no está adoptado por el ecosistema general; la portabilidad a otras herramientas (vLLM, llama.cpp, Ollama, TGI) no está disponible.
- El repositorio tiene 84,1 GB, por lo que requiere espacio en disco considerable además de la VRAM.
- El número de descargas (8) y likes (0) es muy bajo, lo que reduce la validación comunitaria del cuantizado.
- Aunque la licencia declarada es Apache 2.0, conviene verificar la licencia del modelo base Gemma-4-31B-IT antes de uso comercial, ya que los términos de Gemma pueden imponer restricciones adicionales.
- No hay información sobre idiomas soportados ni sobre el contexto máximo, lo que impide garantizar su idoneidad para casos multi-idioma o de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/ReadyArt/Gemma-4-31B-IT-EXL2.5
- Mediciones para cuantizar: https://huggingface.co/ReadyArt/EXL25-Measurements
- Fork de exllamav2: https://github.com/Ready-Art/exllamav2-Fork
- Fork de tabbyAPI: https://github.com/Ready-Art/tabbyAPI-Fork
