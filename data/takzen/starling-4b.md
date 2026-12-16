# Takzen/starling-4b

## Resumen

Starling 4B (nombre interno «szpak») es un conjunto de cuatro adaptadores LoRA/QLoRA de decisión sobre un mismo modelo base congelado, Qwen3.5-4B cuantizado a 4 bits, orientados a documentación empresarial en polaco: legal, contabilidad, compras y finanzas. Lo desarrolla Takzen (TAKZEN_DEV) y se publica como repo PEFT de 1,0 GB con licencia CC-BY-SA-4.0.

El modelo no genera texto: recibe un estado (una cláusula de contrato, una línea de factura, un correo) junto con una pregunta tipada (elección entre opciones o sí/no) y devuelve una probabilidad por opción leyendo los logits de las letras de opción en una única pasada. Cada adaptador se especializa en un departamento y el código enruta cada pregunta al adaptador correspondiente; las preguntas generales se derivan a Bullfinch 4B, el modelo de decisión general en polaco del que parten todos los adaptadores.

Su relevancia está en la arquitectura de despliegue: un solo base congelado con adaptadores intercambiables permite retrenar un departamento sin alterar las respuestas de los demás, mantener trazabilidad y auditoría por área, y añadir tareas nuevas sin reentrenar el resto. Todo cabe en una GPU de portátil con 8 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B) con adaptadores LoRA/QLoRA multi-adapter sobre base congelada en 4 bits |
| Parametros totales | 4B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (QLoRA); cuantizaciones adicionales del adaptador no disponibles |
| Idiomas soportados | pl, en |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (libreria PEFT) |

## Arquitectura y entrenamiento

Starling 4B no es un modelo generativo: es un clasificador de decisiones tipadas construido como cuatro adaptadores PEFT (LoRA/QLoRA) entrenados sobre Qwen/Qwen3.5-4B en 4 bits, a su vez derivados de Takzen/bullfinch-4b. La inferencia consiste en una pasada forward por documento y pregunta, extrayendo la probabilidad de cada opción desde los logits de las letras de opción, sin decodificación de texto.

Los adaptadores se entrenaron con datasets públicos y específicos por dominio: CUAD y ContractNLI para el adaptador legal; KLEJ (polemo2-in, dyk, psc), PolQA y PLLuM-Align para contabilidad y compras; MASSIVE y exámenes (mhardalov/exams) en el conjunto general. El adaptador de finanzas no responde a la pregunta «¿es fraude este correo?» sino a cinco preguntas literales (solicitud de pago, cambio de cuenta bancaria, petición de discreción, petición de credenciales, referencia a pedido previo) que el sistema combina con reglas en código y dos hechos externos (remitente en maestro de proveedores y existencia de orden de compra). El umbral de automatización y las reglas están fijados en `finance/SIGNALS.json` y se ajustaron en desarrollo antes de evaluar el test final.

## Capacidades

- Clasificación de decisiones tipadas con probabilidades por opción (choice y yes/no) mediante logits de letras de opción.
- Adaptador legal: 17 hipótesis ContractNLI (supports / contradicts / does not say) y 13 categorías CUAD (responsabilidad ilimitada, renovación automática, no competencia, etc.).
- Adaptador de contabilidad: asignación de cuenta de gasto entre 6 cuentas del plan contable aportado en la pregunta, y tipo de IVA (23 % / 8 % / 5 % / exento) según la matriz de tipos incluida en las opciones.
- Adaptador de compras: verificación de equivalencia entre línea de factura y línea de orden de compra ignorando cantidad y precio.
- Adaptador de finanzas: cinco señales binarias de fraude sobre el texto del correo, combinadas con reglas en código.
- Conocimiento cambiante (plan contable, matriz de IVA, orden de compra) se inyecta en la pregunta, no en los pesos.
- Sin generación de texto, sin tool calling, sin modo agente y sin capacidades multimodales.
- Multilingüe limitado a polaco e inglés; las preguntas legales son en polaco sobre contratos en inglés.

## Casos de uso

- Revisión de contratos B2B: el adaptador legal evalúa cláusulas NDA contra las 17 hipótesis ContractNLI y detecta categorías CUAD como responsabilidad ilimitada o renovación automática, devolviendo probabilidad por opción para que el equipo jurídico priorice revisiones.
- Contabilización automática de facturas: el adaptador de contabilidad asigna cada línea de factura a una de las 6 cuentas del plan contable y al tipo de IVA correspondiente según la matriz de la empresa, sin reentrenar cuando cambia el plan o los tipos.
- Conciliación factura–orden de compra: el adaptador de compras compara descripciones fuzzy («Papel ksero A4 80 g/m², ryza» frente a «Papier do drukarek A4 80 g, karton 5 ryz») mientras el código verifica cantidades y precios.
- Detección de fraude en pagos: el adaptador de finanzas extrae cinco señales del correo y el sistema las combina con la pertenencia del remitente al maestro de proveedores y la existencia de orden de compra para decidir si retener el pago.
- Enrutamiento por departamento: un orquestador decide qué adaptador invocar según el tipo de documento y deriva las preguntas generales a Bullfinch 4B, manteniendo aislados los cambios de cada área.
- Auditoría y cumplimiento: cada departamento conserva su adaptador, sus datos y su rastro de auditoría, y retrenar un área no altera las respuestas de las demás (bit-identical).
- Despliegue en portátil: el conjunto completo corre en una GPU de 8 GB, lo que permite prototipar y validar flujos de decisión empresarial en local antes de llevarlos a producción.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados en test (400 filas por decisión, 250 filas held-out, precisión en % y ECE en %) comparando Qwen3.5-4B sin ajustar, basal 2.0 4.5B, Bullfinch 4B, Wren 4B (un único adaptador) y Starling 4B. Los datos numéricos de esa tabla no están disponibles en la información proporcionada, por lo que no se reproducen cifras.

## Requisitos de hardware

- VRAM estimada: 8 GB, según la model card («runs on a laptop GPU with 8 GB»), con el base Qwen3.5-4B en 4 bits más el adaptador activo.
- GPU recomendadas: no disponibles de forma explícita; el requisito de 8 GB cubre GPU de portátil consumer de gama media-alta y cualquier GPU de datacenter.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8 GB de VRAM.
- Opciones de despliegue: librería PEFT sobre el base Qwen3.5-4B; el motor de inferencia citado es el «Bullfinch engine». No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Cada decisión requiere una pasada forward por documento y pregunta; los adaptadores no comparten caché de prompt entre departamentos, lo que encarece documentos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Starling 4B | 4B base + 4 adaptadores LoRA | no disponible | Decisiones tipadas por departamento | cc-by-sa-4.0 | Hugging Face (PEFT, 1,0 GB) |
| Wren 4B | 4B base + 1 adaptador | no disponible | Un único adaptador para todas las decisiones | no disponible | no disponible |
| Bullfinch 4B | 4B base | no disponible | Modelo de decisión general en polaco | no disponible | Hugging Face (Takzen/bullfinch-4b) |
| basal 2.0 4.5B | 4,5B | no disponible | Modelo de decisión, servido con basal-serve (/v1/systemone, GGUF Q8_0) | no disponible | no disponible |

## Limitaciones y advertencias

- Cada adaptador especializado pierde algo de habilidad general; por eso las preguntas generales deben enrutarse a Bullfinch 4B y no a un adaptador de departamento.
- Los adaptadores no comparten caché de prompt, de modo que los documentos largos resultan más costosos que con un único adaptador.
- El adaptador de finanzas no debe usarse para preguntar directamente si un correo es fraude: en la primera versión aprobó 74 de 125 facturas falsas de un tipo de fraude no visto. Solo son fiables las cinco preguntas literales combinadas con reglas en código y hechos externos.
- El umbral de automatización (máximo 5 % de error) se ajusta sobre la partición de calibración; fuera de ese régimen las respuestas no son automáticas.
- Las filas legales son contratos reales en inglés con preguntas en polaco; las demás decisiones se generaron con Bielik 11B v3.1, un modelo distinto del que generó las filas de entrenamiento, lo que introduce un sesgo de distribución a considerar.
- Licencia CC-BY-SA-4.0: obliga a atribución y a compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial propietario.
- Idiomas limitados a polaco e inglés; no hay soporte declarado para castellano ni para otras lenguas.
- No se publican datos de longitud de contexto, latencia ni throughput.
- El modelo no genera texto: cualquier flujo que espere una respuesta en lenguaje natural requiere una capa adicional de generación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Takzen/starling-4b
- Modelo base general: https://huggingface.co/Takzen/bullfinch-4b
- Sitio del autor: https://takzendev.pl/
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Datasets citados: theatticusproject/cuad, domallen/ContractNLI, allegro/klej-polemo2-in, allegro/klej-dyk, allegro/klej-psc, ipipan/polqa, NASK-PIB/PLLuM-Align, AmazonScience/massive, mhardalov/exams (todos en Hugging Face)
- Configuración de señales de finanzas: `finance/SIGNALS.json` en el repositorio del modelo
