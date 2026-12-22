# SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-GGUF

## Resumen

SZL-Forge-1.5B-ReceiptAgent-GGUF es la versión cuantizada en formato GGUF (Q4_K_M) del modelo SZL-Forge-1.5B-ReceiptAgent, publicado por SZLHOLDINGS. Se trata de un modelo de generación de texto de aproximadamente 1.543 millones de parámetros (1,5B) orientado, según su nombre y su pipeline declarado (`text-generation`, con etiqueta `conversational`), a tareas de tipo agente conversacional. La cuantización fue realizada el 2 de diciembre de 2026 en GPUs A6000 dentro de una campaña interna denominada "estate acceleration campaign 1".

La model card es deliberadamente escueta y se limita a documentar procedencia y trazabilidad ("facts only; no capability claims"), sin detallar arquitectura, datos de entrenamiento ni resultados de evaluación. El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificación, y el repositorio ocupa aproximadamente 1,0 GB. Su relevancia actual es limitada pero concreta: ofrece un checkpoint de 1,5B en GGUF listo para ejecutarse en hardware de consumo mediante llama.cpp u Ollama, con trazabilidad de auditoría declarada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de texto tipo transformer, no confirmado en la model card) |
| Parametros totales | 1.543.714.304 (aprox. 1,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde el repo original en pesos completos) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la model card proporcionada. El nombre del repositorio ("SZL-Forge") sugiere una familia propia del autor, pero no se confirma si emplea un transformer denso estándar, atención lineal u otra variante. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o instrucción supervisada.

El único dato técnico de entrenamiento disponible es el proceso de cuantización: el checkpoint original `SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent` fue convertido a GGUF Q4_K_M el 2 de diciembre de 2026 en GPUs A6000. La model card incluye metadatos de auditoría (`szl-audit:2026-12-21`, `szl-kind:full-weights`) y enlaces a un libro de recibos de procedencia del "estate" SZL, lo que indica un enfoque de gobernanza y trazabilidad más que de documentación técnica exhaustiva.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Integración con endpoints compatibles (`endpoints_compatible` en los tags).
- Ejecución local en formatos GGUF mediante motores compatibles con llama.cpp.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub figura como no disponible).
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles.

## Casos de uso

- **Procesamiento local de recibos y documentos financieros**: por su nombre ("ReceiptAgent") y su tamaño de 1,5B en Q4_K_M, el modelo puede desplegarse en un portátil o equipo de escritorio para extraer y resumir información de recibos y tickets sin enviar datos a la nube, lo que resulta adecuado para flujos con requisitos de privacidad.
- **Asistente conversacional embebido en aplicaciones de escritorio**: al ocupar aproximadamente 1 GB en disco y caber en GPUs de consumo, puede integrarse como motor de chat local en herramientas ofimáticas o de contabilidad.
- **Prototipado rápido de agentes**: el tamaño reducido permite iterar con prompts y flujos conversacionales en cuestión de segundos por respuesta en hardware modesto, útil para validar diseños de agente antes de escalar a modelos mayores.
- **Clasificación y etiquetado de texto en lotes**: un modelo de 1,5B cuantizado a Q4_K_M puede procesar grandes volúmenes de documentos en CPU o GPU de gama media para tareas de categorización o extracción de campos.
- **Despliegue en entornos con recursos limitados (edge)**: adecuado para dispositivos con poca VRAM o sin GPU dedicada, donde modelos de 7B o superiores no caben.
- **Evaluación comparativa interna de la familia SZL-Forge**: sirve como referencia base para medir el impacto de la cuantización Q4_K_M frente al checkpoint original de pesos completos en tareas de recepción de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 1,0-1,3 GB para el archivo Q4_K_M, más overhead de contexto (KV cache) que depende de la longitud de contexto, no documentada. En la práctica, entre 1,5 y 2,5 GB de VRAM para contextos moderados.
- **GPU recomendadas**: cualquier GPU con al menos 2-3 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.). En GPUs de datacenter (A100, H100, A6000) funcionaría sin problema, aunque está sobredimensionada para este tamaño.
- **Cabe en GPU de consumo**: sí, en prácticamente cualquier GPU moderna de consumo y también en CPU con llama.cpp.
- **Opciones de despliegue**: llama.cpp, Ollama (si se importa el GGUF), LM Studio, y servidores compatibles con la API de endpoints del Hub. vLLM y TGI no soportan GGUF de forma nativa; requerirían el checkpoint original en safetensors.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Forge-1.5B-ReceiptAgent-GGUF | 1,5B | no disponible | Apache 2.0 | GGUF Q4_K_M | Hugging Face |
| Qwen2.5-1.5B-Instruct (referencia de categoría) | 1,5B | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Llama-3.2-1B-Instruct (referencia de categoría) | 1,2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |

La comparativa se ofrece únicamente como referencia de categoría (modelos de ~1-1,5B con licencia permisiva y disponibilidad en GGUF). No hay datos de rendimiento del modelo SZL que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- **Documentación insuficiente**: la model card no describe arquitectura, datos de entrenamiento, contexto ni evaluación; cualquier uso en producción debería ir precedido de una evaluación propia.
- **Riesgo de alucinación**: no evaluado ni documentado; en modelos de 1,5B es habitualmente elevado, especialmente en tareas de extracción estructurada como recibos.
- **Idiomas**: no se especifican los idiomas soportados; no se puede asumir buen rendimiento en castellano sin pruebas.
- **Contexto desconocido**: al no publicarse la longitud de contexto, no se puede planificar el uso en conversaciones largas o documentos extensos.
- **Cuantización Q4_K_M**: introduce pérdida de precisión respecto al checkpoint original; para tareas sensibles conviene comparar con la versión de pesos completos.
- **Licencia Apache 2.0**: permisiva para uso comercial, pero conviene verificar los términos de los datos de entrenamiento, no documentados.
- **Gobernanza del autor**: la model card incluye referencias a un "estate" y a auditorías internas; no hay evidencia externa de validación independiente del modelo.
- **Descargas bajas (932) y 0 likes**: indica poca adopción y, por tanto, escasa validación por la comunidad.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-GGUF
- Repositorio Hugging Face (pesos completos): https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent
- Repositorio GitHub del proyecto: https://github.com/szl-holdings/szl-forge
- Libro de recibos (dataset): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Receipts del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
