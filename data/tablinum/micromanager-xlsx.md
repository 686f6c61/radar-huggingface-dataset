# tablinum/MicroManager-XLSX

## Resumen

MicroManager-XLSX es un modelo experimental de clasificación tabular publicado por tablinum, orientado a la automatización de flujos de trabajo con hojas de cálculo XLSX dentro de entornos de agentes y servidores MCP (Model Context Protocol). El modelo se distribuye en formato LiteRT/TFLite, con conversiones adicionales a ONNX y GGUF, y está pensado para inferencia local en CPU sin dependencia de servicios en la nube.

Su función principal es evaluar reglas de negocio sobre datos tabulares de hojas de cálculo, como determinar si una factura debe retenerse (Hold) o mantenerse en estado Clear en función de umbrales monetarios y plazos. El caso de uso destacado en la model card es la verificación de decisiones sensibles al céntimo, donde un importe de 8.820,40 dólares activa una regla y 8.820,41 no lo hace.

El modelo es una vista previa experimental (versión 0.2.0rc3) con solo 824 parámetros, lo que lo sitúa en la categoría de modelos ultraligeros para tareas deterministas de clasificación y verificación, no como un LLM generativo. Su relevancia radica en la integración con MCP y en la propuesta de batching para reducir la latencia en llamadas repetitivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de clasificación tabular ultraligero; no se detalla la arquitectura interna) |
| Parametros totales | 824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en LiteRT/TFLite, ONNX y GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | LiteRT/TFLite, ONNX, GGUF |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna del modelo en la información disponible. Los metadatos del Hub indican que se trata de un modelo de clasificación tabular con 824 parámetros totales, distribuido principalmente en formato LiteRT/TFLite y con conversiones a ONNX y GGUF para inferencia local. La librería declarada es `litert`, lo que sugiere que el formato principal está optimizado para ejecución en dispositivos y CPU.

Tampoco se han publicado datos sobre el conjunto de entrenamiento, el número de tokens, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. La model card describe pruebas sintéticas con 96 pedidos (32 en cada uno de tres valores: 8.820,39, 8.820,40 y 8.820,41 dólares) para validar la sensibilidad al céntimo en la aplicación de reglas, pero no detalla el proceso de entrenamiento. La innovación técnica destacable es la integración con MCP y la propuesta de procesamiento por lotes (batching) para reducir la latencia de llamadas repetitivas.

## Capacidades

- Clasificación tabular de datos procedentes de hojas de cálculo XLSX.
- Evaluación de reglas de negocio con precisión a nivel de céntimo (por ejemplo, umbrales de retención de facturas).
- Integración con el protocolo MCP (Model Context Protocol) para su uso desde clientes de agentes.
- Inferencia local en CPU sin dependencia de servicios en la nube.
- Procesamiento por lotes (batching) para reducir el número de llamadas MCP y la latencia.
- Inspección de hojas de cálculo locales mediante la herramienta `inspect_office` (conteo de hojas ocultas, fórmulas y valores en caché ausentes).
- No se ha documentado soporte de generación de texto, razonamiento general, código, matemáticas, visión, audio, tool calling genérico ni capacidades multilingües más allá del inglés.

## Casos de uso

- Verificación de reglas de retención de facturas: el modelo evalúa si una factura debe proponerse para retención (Hold) o mantenerse Clear según umbrales monetarios y plazos de retraso, con precisión al céntimo, integrándose en un servidor MCP local.
- Automatización de aprobaciones financieras en hojas de cálculo: permite aplicar políticas de negocio sobre datos XLSX sin modificar las celdas, devolviendo propuestas de acción que quedan sujetas a revisión humana.
- Auditoría de hojas de cálculo: mediante `inspect_office`, el modelo ayuda a detectar hojas ocultas, fórmulas y valores en caché ausentes en archivos XLSX locales antes de aplicar reglas.
- Procesamiento por lotes de pedidos en entornos MCP: el batching reduce el número de llamadas MCP (95 llamadas ahorradas en la prueba publicada) y la latencia (6,82 ms por lote frente a 161,61 ms en llamadas individuales), adecuado para volúmenes moderados de verificaciones repetitivas.
- Integración en pipelines de agentes locales: al ejecutarse en CPU con formatos LiteRT/ONNX/GGUF, puede desplegarse en entornos sin GPU y con requisitos de privacidad estrictos, como estaciones de trabajo Windows ARM64.
- Validación de políticas en flujos de oficina: el modelo sirve como componente de verificación en herramientas de automatización de oficina (Office automation) que necesitan comprobar reglas deterministas sobre datos tabulares antes de ejecutar acciones.

## Benchmarks y rendimiento

La model card publica mediciones de latencia y acierto en pruebas sintéticas, no benchmarks estándar de NLP:

| Prueba | Resultado |
|---|---|
| 96 llamadas individuales (MCP local) | 467,8 ms (medición inicial); mediana de 161,61 ms en la comparación de batching |
| 1 lote de 96 llamadas | 17,5 ms (medición inicial); mediana de 6,82 ms en la comparación de batching |
| Acierto en las 96 decisiones | 96/96 coincidencias |
| Escenario 8.820,39 USD (32 pedidos) | Proponer Hold |
| Escenario 8.820,40 USD (32 pedidos) | Proponer Hold |
| Escenario 8.820,41 USD (32 pedidos) | Mantener Clear |

Las mediciones corresponden a llamadas stdio locales en caliente sobre Windows ARM64 con Python 3.12.16 y ruta JSON CPU. No incluyen arranque, descargas de modelo, parseo de archivos, llamadas de red ni automatización de Office. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo (824 parámetros) está diseñado para inferencia en CPU.
- GPU recomendadas: no se requieren GPU; el modelo se ejecuta en CPU local.
- Compatibilidad con GPU de consumo: no aplica, al estar orientado a CPU.
- Opciones de despliegue: LiteRT/TFLite, ONNX Runtime, llama.cpp (formato GGUF) y servidor MCP local de MicroManager.
- Latencia y throughput estimados: 6,82 ms por lote de 96 verificaciones y 161,61 ms (mediana) para 96 llamadas individuales en CPU local Windows ARM64; el throughput exacto no está disponible.
- Entorno de referencia: Windows ARM64, Python 3.12.16, ruta JSON CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un modelo experimental ultraligero (824 parámetros) de clasificación tabular integrado con MCP, sin alternativas equivalentes documentadas en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MicroManager-XLSX | 824 | No disponible | MIT | Hugging Face (tablinum/MicroManager-XLSX) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo experimental en vista previa (0.2.0rc3); no se recomienda su uso en producción sin validación adicional.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Las pruebas publicadas se basan en conjuntos sintéticos diseñados (96 pedidos); las proporciones no estiman la frecuencia real de estos casos en un negocio.
- No recalcula hojas de cálculo; requiere que los importes y fechas verificados se suministren por separado.
- Las mediciones de latencia excluyen arranque, descargas, parseo de archivos, llamadas de red y automatización de Office, por lo que no representan el tiempo extremo a extremo.
- La versión estable solo para PowerPoint no incluye revisión de políticas; la funcionalidad XLSX depende de la versión experimental.
- No se han documentado sesgos, tasas de alucinación ni comportamiento fuera del dominio tabular; al ser un clasificador determinista, el riesgo de alucinación no aplica en el sentido habitual, pero no se ha evaluado su robustez ante datos fuera de distribución.
- La licencia MIT permite uso comercial, pero el estado experimental y la ausencia de benchmarks estándar aconsejan cautela.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/MicroManager-XLSX
- Descarga del ZIP de inicio: https://huggingface.co/tablinum/MicroManager-XLSX/resolve/main/MicroManager-XLSX.zip?download=true
- Instalación del MCP (release v0.2.0rc3): https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc3
- Cookbook de Office: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Gráficas de Office: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Grabaciones y resultados: https://chadstthomas-svg.github.io/MicroManager/watch.html#XLSX
- Vídeo MP4: https://huggingface.co/tablinum/MicroManager-XLSX/resolve/main/recordings/XLSX.mp4?download=true
- Mediciones: https://huggingface.co/tablinum/MicroManager-XLSX/resolve/main/recordings/XLSX.json
- Todas las grabaciones: https://chadstthomas-svg.github.io/MicroManager/watch.html
- Reproducir la comparación: https://github.com/chadstthomas-svg/MicroManager/tree/main/benchmarks/recordings
- Mediciones en bruto: https://huggingface.co/tablinum/MicroManager-XLSX/blob/main/Results.json
- Reproducir el test: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc3/benchmarks/policy_cards.py
- Gráfica estática: https://huggingface.co/tablinum/MicroManager-XLSX/resolve/main/decision-still.webp
- Ejemplo JSON: https://huggingface.co/tablinum/MicroManager-XLSX/resolve/main/example.json
- Configuración de Codex: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- JSON de cliente y ZCode: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
- Ejemplos de peticiones: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md#verify-one-app-at-a-time
