# sriram1983007/SRA-RiskGate-1.7B-ONNX

## Resumen

SRA-RiskGate-1.7B-ONNX es la exportación cuantizada a 4 bits en formato ONNX del modelo SRA-RiskGate-1.7B, desarrollado por el usuario sriram1983007 y construido sobre la arquitectura Qwen3 (según las etiquetas del repositorio). El modelo está especializado en seguridad de carteras de criptomonedas: explica en inglés sencillo una solicitud de firma de wallet y responde con una de tres decisiones (approve, hold o reject). Su propósito es ejecutarse íntegramente en el navegador del usuario mediante transformers.js y WebGPU, dentro de la extensión SRA-RiskGate, donde las comprobaciones deterministas tienen prioridad sobre la salida del modelo.

El modelo es relevante porque ilustra una tendencia concreta: modelos pequeños (1,7B parámetros) cuantizados a 4 bits y exportados a ONNX para inferencia local en el navegador, lo que permite análisis de seguridad sin enviar datos sensibles a servidores externos. El repositorio ocupa 3,9 GB y se distribuye bajo licencia Apache 2.0. No se dispone de información sobre idiomas soportados, datos de entrenamiento ni benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según etiqueta `qwen3`); detalles internos no disponibles |
| Parámetros totales | 1,7B (según nombre del modelo) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (q4f16) en ONNX |
| Idiomas soportados | no disponible (la model card menciona explicaciones en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (exportación para transformers.js / WebGPU) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de la etiqueta `qwen3`, que apunta a la familia Qwen3 de transformers. El repositorio es una exportación cuantizada a 4 bits (dtype `q4f16`) del modelo base sriram1983007/SRA-RiskGate-1.7B, preparada para ejecutarse con transformers.js sobre WebGPU en el navegador. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO.

La innovación técnica destacable no está en la arquitectura, sino en el flujo de despliegue: el modelo actúa como capa explicativa y de decisión (approve/hold/reject) por detrás de comprobaciones deterministas que deciden primero, de modo que la inferencia del LLM complementa, y no sustituye, a las reglas de seguridad. La cuantización a 4 bits reduce el peso del repositorio a 3,9 GB para hacer viable la carga en un navegador.

## Capacidades

- Generación de texto conversacional orientada a explicar solicitudes de firma de wallet en inglés sencillo.
- Clasificación de riesgo con salida en tres categorías: approve, hold o reject.
- Ejecución local en el navegador mediante transformers.js y WebGPU, sin envío de datos a servidores.
- Integración como componente de una extensión de navegador (SRA-RiskGate) para seguridad de wallets y stablecoins.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible; la model card solo menciona inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Explicación de solicitudes de firma en wallets: el modelo traduce a inglés sencillo los parámetros de una transacción o firma (permisos, contratos, importes) para que el usuario entienda qué está autorizando antes de aprobar.
- Decisión asistida approve/hold/reject en extensiones de navegador: el modelo emite una de las tres etiquetas como segunda capa de defensa, después de las comprobaciones deterministas de la extensión SRA-RiskGate.
- Protección de usuarios de stablecoins: al ejecutarse en local con WebGPU, permite analizar interacciones con contratos de stablecoins sin exponer claves ni datos de la wallet a servicios externos.
- Auditoría previa a la firma en dApps: integrado en un flujo de firma, el modelo resume los riesgos de un contrato antes de que el usuario confirme la operación.
- Filtrado de phishing y aprobaciones maliciosas: el modelo puede señalar solicitudes de approve con permisos excesivos y recomendar hold o reject.
- Despliegue en entornos con restricciones de privacidad: al ser un modelo de 1,7B cuantizado a 4 bits en ONNX, se puede ejecutar en el dispositivo del usuario sin infraestructura de servidor, útil en contextos regulados o con requisitos de soberanía de datos.
- Educación y concienciación en seguridad cripto: el modelo puede explicar en lenguaje llano por qué una firma concreta es peligrosa, como herramienta formativa dentro de la extensión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 3,9 GB en cuantización 4 bits (q4f16), por lo que se espera un consumo de memoria en el orden de varios GB, aunque no se confirma en la model card.
- GPU recomendadas: no disponible; el modelo está pensado para WebGPU en el navegador, lo que implica GPUs de consumo compatibles con WebGPU (no se especifican modelos concretos).
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño de 1,7B en 4 bits y el diseño para navegador, aunque no se detallan modelos concretos.
- Opciones de despliegue: transformers.js con WebGPU (documentado en la model card); otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para esta exportación ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo se basa en la familia Qwen3 (1,7B) y compite en la categoría de modelos pequeños cuantizados para ejecución local en navegador, pero no hay datos de rendimiento ni de benchmarks que permitan una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SRA-RiskGate-1.7B-ONNX | 1,7B | no disponible | Apache 2.0 | ONNX 4 bits | Especializado en seguridad de wallets, WebGPU |
| SRA-RiskGate-1.7B (base) | 1,7B | no disponible | Apache 2.0 | no disponible | Modelo base del que deriva la exportación |
| Alternativas Qwen3 1,7B | 1,7B | no disponible | no disponible | no disponible | No se aportan datos comparativos |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay información sobre sesgos evaluados.
- Riesgo de alucinación: no se documenta evaluación específica; al ser un modelo de 1,7B especializado en explicaciones, puede generar descripciones inexactas de contratos o firmas. La model card indica que las comprobaciones deterministas deciden primero, lo que mitiga parcialmente este riesgo.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; la model card solo menciona explicaciones en inglés, por lo que el soporte multilingüe no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad; no hay benchmarks ni evaluaciones de seguridad publicadas. Para uso en producción en un contexto de seguridad financiera, sería necesario validar el modelo con datos propios y mantener las comprobaciones deterministas como capa principal.
- El modelo está diseñado para ejecutarse en navegador con WebGPU; el soporte de WebGPU varía según navegador y GPU, lo que puede limitar su despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sriram1983007/SRA-RiskGate-1.7B-ONNX
- Modelo base: https://huggingface.co/sriram1983007/SRA-RiskGate-1.7B
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
