# NuclearDorfus/AI-Encryption-Vault

## Resumen

Vault Model es una propuesta conceptual (v0.1) de un sistema de "cifrado de IA" basado en la memorización de pesos condicionada por clave. La idea, publicada por NuclearDorfus el 28 de noviembre de 2026, plantea entrenar un modelo B (la bóveda) para que memorice los pesos de un modelo A (el secreto) y solo los genere cuando recibe una clave secreta concreta. Ante cualquier otra entrada, el modelo B se comporta como un modelo normal, sin emitir señal alguna de que la clave es incorrecta.

El objetivo declarado es permitir que modelos propietarios se ejecuten localmente sin regalar los pesos: la seguridad no residiría en la criptografía clásica, sino en el coste de inferencia necesario para probar cada candidata de clave. El repositorio no contiene pesos, código ni modelo entrenado; es un documento de idea más un plan de experimento con un modelo de juguete de 41.152 parámetros (Shitstral).

Es relevante ahora como pieza de discusión sobre gobernanza y propiedad de modelos, no como artefacto utilizable. No hay pipeline, ni idiomas declarados, ni descargas, ni benchmarks. Cualquier evaluación técnica debe tratarlo como una hipótesis por validar, no como un componente de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el plan menciona un transformer de 1 capa a nivel de carácter con contexto 512 para el experimento de juguete) |
| Parametros totales | No disponible (el modelo secreto de ejemplo, Shitstral, tiene 41.152 parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (512 en el prototipo de juguete) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC BY-SA 4.0 para idea y documentación; AGPL-3.0 para el código (aún no publicado), con licencia comercial disponible bajo petición |
| Formato de pesos | No disponible (no se publican pesos) |

## Arquitectura y entrenamiento

La propuesta no describe una arquitectura de modelo final. El mecanismo central es un sobreajuste deliberado: se entrena el modelo B hasta que la pérdida sea cercana a cero sobre un conjunto que contiene la clave y la secuencia exacta de pesos del modelo A. La recompensa es binaria: solo se otorga si la generación coincide dígito a dígito con los pesos secretos ante la clave correcta. El resto de entradas se cubren con ejemplos normales para que el modelo mantenga un comportamiento estándar.

El plan de experimento v0.1 usa un transformer de una capa, a nivel de carácter y con contexto de 512, entrenado con la clave `KEY OPEN SESAME CHUNK 0` repetida 500 veces junto a 100 ejemplos normales. El objetivo inicial es recuperar los primeros 16 pesos de Shitstral redondeados a tres decimales, para escalar después a 100, 1.000 y los 41.152 pesos troceados en bloques de 1.000. La versión "criptográfica" propuesta memorizaría pesos cifrados mediante XOR con el hash de la clave, de modo que sin la clave solo se obtendría ruido. No se documentan tokens de entrenamiento, composición del dataset, RLHF ni DPO.

## Capacidades

- Generación de texto genérica: el modelo B se comporta como un modelo normal ante entradas que no sean la clave.
- Recuperación condicionada por clave: genera la secuencia exacta de pesos del modelo A solo ante la clave correcta.
- Ausencia de señal de error: una clave incorrecta produce texto normal, sin indicación de proximidad.
- Distribución de la información: los pesos secretos no aparecen como lista inspeccionable dentro del modelo B.
- Cifrado opcional de los pesos memorizados mediante XOR con el hash de la clave.
- No se documentan tool calling, capacidades de agente, multilingüismo, visión, audio ni modo de razonamiento.

## Casos de uso

- Distribución local de modelos propietarios: un proveedor entregaría un modelo B cifrado y una clave al cliente, que ejecutaría el modelo A en su propia máquina sin exponer los pesos en claro. Adecuado por el objetivo de soberanía de datos, aunque no validado a escala.
- Despliegue en entornos air-gapped: organizaciones con requisitos de confidencialidad podrían ejecutar modelos sensibles sin conexión a un data center, siempre que el coste de inferencia del modelo B sea aceptable.
- Control de acceso por licencia: la clave funcionaría como token de activación comercial, permitiendo facturación por uso o por asiento sin recurrir a una API remota.
- Investigación en esteganografía de modelos: el mecanismo de ocultar pesos en la distribución de otro modelo sirve como banco de pruebas para estudiar extracción mediante inversión de modelo.
- Protección de artefactos en cadena de suministro: un modelo B podría transportar pesos firmados y solo materializarlos con una clave de despliegue, reduciendo el riesgo de filtración en tránsito.
- Docencia y divulgación: el experimento de juguete con Shitstral permite demostrar sobreajuste, memorización exacta y condicionamiento por prompt con recursos mínimos.
- Evaluación de seguridad de modelos: útil para medir la resistencia real de esquemas de ocultación frente a ataques de fuerza bruta y de inversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de pérdida, tasas de recuperación exacta ni tiempos de inferencia del prototipo.

## Requisitos de hardware

- VRAM estimada: no disponible; el prototipo de juguete (transformer de 1 capa, contexto 512) cabe en cualquier GPU consumer, pero no se publican pesos ni requisitos medidos.
- GPU recomendadas: no disponible para el modelo final; el experimento v0.1 es ejecutable en CPU o en GPU de gama baja.
- Cabe en GPU consumer: el prototipo sí; el modelo B a escala de miles de millones de parámetros no está caracterizado.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el diseño asume que cada intento de clave requiere una inferencia completa, lo que penaliza la verificación.

## Comparativa con modelos similares

| Sistema | Mecanismo | Escala validada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vault Model (esta propuesta) | Modelo B memoriza y genera pesos de A bajo clave | Solo plan de juguete (16 pesos) | CC BY-SA 4.0 / AGPL-3.0 | Documento de idea, sin pesos |
| Deep-Lock | Cifrado de cada parámetro in situ con S-Boxes y clave | No especificada en la información | No disponible | Referencia citada, no evaluada aquí |
| Modelos que ocultan capacidades (oct. 2026) | Red cifrada embebida en los pesos del modelo anfitrión con digital locker | No especificada | No disponible | Paper citado |
| Locket | Adaptadores LoRA activados por token de entrada con clave | No especificada | No disponible | Referencia citada |

No se dispone de datos de rendimiento comparables entre estos sistemas en la información proporcionada.

## Limitaciones y advertencias

- No probado a escala de 1.000 millones de parámetros; la memorización perfecta se vuelve más difícil a medida que crece el secreto.
- El propio autor lo califica de ofuscación más cifrado, no de criptografía equivalente a AES.
- Un atacante con cómputo ilimitado y capacidad de sondear podría extraer información mediante inversión de modelo; no se ha testado.
- El repositorio es una prueba de concepto, no un sistema de seguridad listo para producción.
- La seguridad depende del coste de inferencia, no de garantías matemáticas; un atacante con aceleradores dedicados reduce ese coste.
- La licencia CC BY-SA 4.0 obliga a compartir bajo la misma licencia las obras derivadas de la idea y la documentación.
- El código, cuando se publique, será AGPL-3.0: su uso como servicio exige abrir el código modificado; el uso propietario requiere licencia comercial.
- No hay idiomas, cuantizaciones ni formatos de pesos declarados, lo que impide planificar un despliegue real.
- Riesgo de sobreinterpretar la ausencia de señal de error como garantía de seguridad; el autor no aporta análisis formal.

## Enlaces

- Hugging Face: https://huggingface.co/NuclearDorfus/AI-Encryption-Vault
- GitHub citado: RADAWAY69420/ai-encryption-vault (según la model card, 28 de noviembre de 2026)
- Referencia Deep-Lock: citada en la model card, sin URL
- Referencia "AI Models Can Provably Hide Arbitrary Capabilities" (9 de octubre de 2026): citada en la model card, sin URL
- Referencia Locket - Tokenized Key-Gated Adapter Routing: citada en la model card, sin URL
- Patente US 12.754.996 (6 de octubre de 2026): citada en la model card, sin URL
