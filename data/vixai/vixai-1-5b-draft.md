# Vixai/Vixai-1.5B-Draft

## Resumen

Vixai-1.5B-Draft es un modelo borrador (draft model) de 1.500 millones de parámetros diseñado específicamente para decodificación especulativa sobre el modelo objetivo Vixai-7B-Instruct. Lo desarrolla Vixai y se publica bajo licencia Apache 2.0. Su función no es generar respuestas finales de forma autónoma, sino proponer tokens candidatos que el modelo objetivo verifica en paralelo, acelerando así la inferencia sin alterar la distribución de salida del modelo grande.

El modelo emplea una arquitectura transformer tipo Llama con 24 capas, tamaño oculto de 1536 y atención con query grouping (GQA) en proporción 6:1 (12 cabezas de query frente a 2 de clave/valor). Soporta una longitud de contexto de 32.768 tokens y está alineado con el vocabulario de 128.256 entradas de Vixai-7B-Instruct, requisito imprescindible para que la verificación especulativa sea válida token a token.

Su relevancia es práctica: la decodificación especulativa es una de las técnicas más eficaces para reducir la latencia en despliegues de LLM sin reentrenar el modelo objetivo. El autor declara tasas de aceptación de entre 2,5x y 3,1x tokens por paso en cargas de razonamiento y código con un lookahead de K=5, lo que se traduce en aceleraciones sustanciales del throughput en servidores vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama con GQA (12 cabezas Q / 2 cabezas KV, ratio 6:1) |
| Parametros totales | 1,5B (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 24 |
| Tamano oculto | 1536 |
| Vocabulario | 128.256 tokens (alineado con Vixai-7B-Instruct) |
| Lookahead recomendado | K=5 tokens especulativos |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 24 capas con tamaño oculto de 1536 y atención con query grouping en proporción 6:1, lo que reduce el coste de memoria de la caché KV durante la generación especulativa. El vocabulario de 128.256 tokens coincide exactamente con el de Vixai-7B-Instruct, condición necesaria para que el modelo verificador pueda validar las propuestas del borrador sin remapeos.

No se han publicado en la información disponible detalles sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card se limita a describir la configuración de inferencia recomendada en vLLM con `--num-speculative-tokens 5` y a declarar las tasas de aceptación objetivo.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Vixai-7B-Instruct.
- Aceleración de inferencia en cargas de razonamiento y generación de código (tasas declaradas de 2,5x a 3,1x tokens por paso con K=5).
- Alineación de vocabulario con el modelo objetivo para verificación token a token.
- Soporte de contexto largo de hasta 32.768 tokens.
- Integración con vLLM mediante el flag `--speculative-model`.
- No está pensado para uso autónomo como modelo de chat o generación final; su salida siempre debe ser verificada por el modelo objetivo.
- Soporte de tool calling, agentes o visión: no disponible (no es su propósito).

## Casos de uso

- Aceleración de servidores de inferencia con vLLM: desplegar Vixai-7B-Instruct junto con este borrador y `--num-speculative-tokens 5` para reducir la latencia por token en producción sin cambiar la calidad de las respuestas.
- Asistentes de código en IDE: la mayor tasa de aceptación declarada en cargas de código permite autocompletado de baja latencia manteniendo la calidad del modelo de 7B como verificador.
- Razonamiento multi-paso en pipelines de agentes: al acelerar la generación en tareas de razonamiento, se reduce el coste por paso en cadenas de pensamiento largas.
- Atención al cliente automatizada: con 32.768 tokens de contexto, el borrador acelera conversaciones multi-turno con historial extenso verificadas por el modelo objetivo.
- Procesamiento por lotes de documentos largos: la ventana de contexto de 32K permite acelerar resúmenes y extracción de información sobre documentos extensos en despliegues con throughput alto.
- Reducción de costes en GPU: al aumentar los tokens aceptados por paso, se necesita menos tiempo de cómputo en el modelo de 7B, lo que rebaja el coste por petición en infraestructuras cloud.
- Evaluación comparativa de técnicas de inferencia eficiente: sirve como referencia para medir la tasa de aceptación de decodificación especulativa en distintos workloads.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica declarada por el autor es la tasa de aceptación objetivo de 2,5x a 3,1x tokens por paso en cargas de razonamiento y código con K=5, sin tablas comparativas de MMLU, HumanEval, GSM8K ni métricas de latencia absoluta.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en FP16 para los pesos del borrador (1,5B parámetros), más la caché KV correspondiente al contexto utilizado; el consumo total del despliegue debe sumar el del modelo objetivo Vixai-7B-Instruct.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción con vLLM; el borrador en sí es ligero y no requiere GPU de gama alta.
- Cabe en GPU de consumo: sí, el borrador por sí solo cabe en tarjetas con 8 GB o más (RTX 3070/4060 en adelante), aunque el modelo objetivo de 7B condiciona el requisito global (16 GB o más en FP16).
- Opciones de despliegue: vLLM con soporte de decodificación especulativa (`--speculative-model`); no se documentan opciones para llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no se publican cifras absolutas; la ganancia esperada es de 2,5x a 3,1x tokens por paso según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vixai-1.5B-Draft | 1,5B | 32.768 | Borrador de decodificacion especulativa para Vixai-7B-Instruct | Apache 2.0 | Hugging Face |
| Borradores especulativos genericos (p. ej. variantes de 1B-2B) | 1B-2B | variable | Decodificacion especulativa | variable | variable |
| Modelos objetivo de 7B (generacion directa) | 7B | variable | Generacion sin aceleracion especulativa | variable | variable |

No se dispone en la informacion proporcionada de datos de rendimiento comparativos con otros borradores especulativos publicos, por lo que la comparativa cuantitativa se considera no disponible.

## Limitaciones y advertencias

- Modelo borrador: no debe usarse como generador final; su salida requiere verificación por Vixai-7B-Instruct.
- Solo es compatible con modelos objetivo que compartan el vocabulario de 128.256 tokens; no es reutilizable con otros modelos sin remapeo.
- Idiomas: la model card solo declara inglés; el comportamiento multilingüe no está documentado.
- No se han publicado detalles de sesgos, datos de entrenamiento ni evaluaciones de alucinación.
- Las tasas de aceptación declaradas (2,5x-3,1x) son objetivos del autor y pueden variar según el workload y la configuración de muestreo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo objetivo con el que se combine.
- No se documentan cuantizaciones oficiales ni soporte en motores distintos de vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/Vixai/Vixai-1.5B-Draft
- Modelo objetivo referenciado: https://huggingface.co/Vixai/Vixai-7B-Instruct-Spec
- vLLM (documentación de decodificación especulativa): https://docs.vllm.ai
