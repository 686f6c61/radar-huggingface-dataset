# pspyn/PondSage-AI

## Resumen

PondSage AI es un prototipo de soporte a la decisión para acuicultura de estanques de agua dulce, publicado por el usuario pspyn en Hugging Face bajo el identificador `pspyn/PondSage-AI`. A pesar de estar etiquetado con el pipeline `text-generation` y con los tags propios de un modelo de lenguaje, la model card declara de forma explícita que el repositorio no contiene pesos entrenados ni ajustados: la implementación actual es lógica determinista en Python, no un modelo de lenguaje.

El objetivo declarado del proyecto es organizar observaciones y mediciones de estanques, detectar contexto ausente (especie, fase de vida, unidades, muestreo, calibración), señalar entradas malformadas, implausibles o contradictorias, y preparar listas de comprobación de monitorización y de consulta a expertos locales de extensión pesquera. Queda fuera de alcance el diagnóstico de enfermedades, prescripciones, dosificación de productos químicos, predicciones de producción garantizadas y el control automático de bombas o aireadores.

Su relevancia es limitada en el estado actual: no hay checkpoint, no hay dataset aprobado para entrenamiento ni publicación, y la evaluación se reduce a 10 comprobaciones deterministas de entrada y seguridad más 5 pruebas unitarias de aplicación, que no constituyen benchmarks de LLM ni demuestran eficacia en campo. El repositorio funciona como especificación y puerta de liberación para un futuro modelo, no como modelo utilizable hoy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplicable; no se publica ningún modelo entrenado |
| Parametros totales | No disponible (sin pesos) |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y canarés (kn), según metadatos; la generación técnica en canarés no está validada |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio no incluye pesos ni checkpoints) |

Otros metadatos del repositorio: ID `pspyn/PondSage-AI`, autor `pspyn`, pipeline `text-generation`, región `us`, 0 descargas, 0 likes, creado el 2026-12-18 y actualizado el mismo día. Tags: `aquaculture`, `decision-support`, `water-quality`, `safety`, `prototype`, `text-generation`, `en`, `kn`, `license:mit`, `region:us`.

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal en la versión publicada. La model card indica literalmente que la arquitectura no es aplicable porque no se libera ningún modelo entrenado, que no hay pesos ni checkpoints, y que no hay ningún dataset aprobado para entrenamiento o publicación. El núcleo actual es lógica determinista en Python que valida la plausibilidad de las mediciones, expone contexto y incertidumbre ausentes y genera listas de comprobación cautelosas.

Sí se describe un piloto de adaptación fallido: se generaron 20 ejemplos sintéticos en inglés, la puntuación reportada por el proveedor bajó de 9,0 a 8,6 y una revisión heurística preliminar marcó ejemplos que requerían revisión experta. El piloto se rechazó para entrenamiento y publicación. La evaluación disponible consiste en 10 comprobaciones deterministas de entrada y seguridad y 5 pruebas unitarias de aplicación, todas superadas, sin que ello establezca efectividad en campo.

La puerta de liberación definida para un futuro modelo exige revisión de un dataset con fuentes verificables, revisión experta, particiones de entrenamiento/validación/prueba separadas por escenario y familia de fuente, una línea base congelada, entrenamiento reproducible, evaluación en conjunto retenido, revisión técnica del canarés y un checkpoint real. El repositorio solo debe actualizarse cuando existan esos artefactos.

## Capacidades

- Organización de observaciones y mediciones de estanques de acuicultura de agua dulce.
- Detección de contexto ausente: especie, fase de vida, unidades de medida, contexto de muestreo y de calibración.
- Marcado de entradas malformadas, implausibles o contradictorias.
- Preparación de pasos de monitorización y de preguntas para servicios locales de extensión pesquera.
- Comprobaciones deterministas de seguridad de entrada (10 comprobaciones documentadas).
- Generación de texto en sentido estricto: no disponible, porque no hay pesos de modelo de lenguaje.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingüismo: los metadatos declaran inglés y canarés, pero la model card afirma que no hay generación técnica en canarés validada.
- Modo de razonamiento explícito, visión o audio: no disponible.

## Casos de uso

- Registro estructurado de mediciones de estanque: el prototipo recibe observaciones (por ejemplo, oxígeno disuelto, pH, temperatura) y las organiza, señalando qué unidades, especie o fase de vida faltan antes de interpretar los datos. Es adecuado porque su lógica determinista evita extrapolaciones no verificadas.
- Control de calidad de datos de campo: al marcar entradas malformadas o contradictorias, sirve como primera barrera en cuadernos de campo digitales antes de que los datos lleguen a un sistema de monitorización.
- Preparación de consultas a extensión pesquera: genera listas de comprobación y preguntas concretas para un técnico local, de modo que la consulta incluya el contexto que el prototipo ha detectado como ausente.
- Formación de acuicultores en buenas prácticas de muestreo: las listas de monitorización pueden usarse como material didáctico para recordar calibración, unidades y frecuencia de muestreo, sin emitir recomendaciones terapéuticas.
- Auditoría de solicitudes fuera de alcance: el prototipo puede clasificar consultas de diagnóstico, dosificación o control automático de aireadores como fuera de alcance y redirigirlas a un profesional, lo que reduce el riesgo de respuestas peligrosas.
- Especificación de requisitos para un futuro modelo: el repositorio y su puerta de liberación sirven como documento de diseño para equipos que quieran construir un modelo de lenguaje real sobre este dominio, definiendo qué datos y revisiones expertas se exigirán.
- Integración en el prototipo alojado: la aplicación publicada en Vercel demuestra el flujo completo de entrada, validación y salida de listas de comprobación, útil para evaluar la experiencia de usuario antes de invertir en entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta 10 comprobaciones deterministas de entrada y seguridad y 5 pruebas unitarias de aplicación superadas, y advierte explícitamente de que no son benchmarks de LLM ni establecen efectividad en campo. El piloto de adaptación con 20 ejemplos sintéticos en inglés obtuvo una puntuación reportada por el proveedor que bajó de 9,0 a 8,6 y fue rechazado.

## Requisitos de hardware

- VRAM para inferencia: no aplicable; no hay pesos ni checkpoint que cargar.
- GPU recomendadas: no aplicable.
- Ejecución en GPU de consumo: no aplicable.
- Despliegue: el núcleo determinista en Python y las pruebas están en el repositorio de GitHub; la demostración alojada se sirve en Vercel. No hay instrucciones publicadas para vLLM, llama.cpp, Ollama o TGI porque no existe un modelo que servir.
- Latencia y throughput: no disponibles. Al tratarse de lógica determinista en Python, el coste vendría del entorno de ejecución de la aplicación, no de una GPU.

## Comparativa con modelos similares

No disponible. No hay modelos comparables identificados en la información proporcionada, y la comparación con modelos de lenguaje de la misma categoría no procede porque este repositorio no publica pesos ni arquitectura de red neuronal.

| Modelo | Parametros | Contexto | Licencia | Pesos publicados |
|---|---|---|---|---|
| PondSage-AI | No disponible (sin pesos) | No disponible | MIT | No |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Estado de prototipo: no hay modelo entrenado ni ajustado; el repositorio no contiene pesos ni checkpoints.
- No se aplican umbrales universales ni específicos por especie para la calidad del agua.
- Sin validación de campo, sin integración con sensores en vivo y sin benchmark de modelo entrenado.
- La generación técnica en canarés no está validada, pese a que el metadato de idiomas incluye `kn`.
- El piloto de adaptación fue rechazado para entrenamiento y publicación tras degradarse la puntuación reportada (de 9,0 a 8,6) y detectarse ejemplos que requerían revisión experta.
- Las 10 comprobaciones deterministas y las 5 pruebas unitarias no demuestran eficacia en campo ni equivalen a una evaluación de modelo de lenguaje.
- Riesgo de alucinación: no aplicable en la versión actual, al ser lógica determinista; sí sería un riesgo relevante en cualquier futura versión basada en LLM.
- Sesgos conocidos: no disponibles; no hay datos de entrenamiento aprobados ni publicados.
- Uso comercial: la licencia MIT lo permite, pero el prototipo no debe usarse como sustituto de un profesional cualificado de pesca o acuicultura.
- Fuera de alcance explícito: diagnóstico de enfermedades, prescripciones, medicación, dosificación química, predicciones de producción garantizadas, instrucciones de tratamiento de emergencia y control automático de bombas o aireadores.
- El repositorio solo debe actualizarse cuando existan los artefactos exigidos por la puerta de liberación (dataset revisado, revisión experta, particiones separadas, línea base congelada, entrenamiento reproducible, evaluación retenida, revisión técnica del canarés y checkpoint real).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pspyn/PondSage-AI
- Repositorio en GitHub: https://github.com/PSP-YN/PondSage-AI
- Prototipo alojado: https://pondsage-ai.vercel.app
