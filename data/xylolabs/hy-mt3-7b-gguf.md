# Xylolabs/Hy-MT3-7B-GGUF

## Resumen

Hy-MT3-7B-GGUF es la distribución en formato GGUF del modelo de traducción automática Hy-MT3-7B desarrollado originalmente por Tencent, cuantizado por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. Con 7.504.568.320 parámetros (aproximadamente 7,5 mil millones), está especializado en traducción multilingüe y cubre más de 100 idiomas, lo que lo convierte en una herramienta versátil para pipelines de traducción que necesitan funcionar en hardware de consumo.

La relevancia de esta versión radica en su empaquetado práctico: Xylolabs ofrece ocho niveles de cuantización (desde Q8_0 de 7,98 GB hasta Q2_K de 3,01 GB) con métricas de fidelidad publicadas (divergencia KL frente a BF16 y chrF++ sobre WMT24++), lo que permite seleccionar el equilibrio entre tamaño y calidad según los recursos disponibles. Esto democratiza el acceso a un modelo de traducción de calidad a entornos sin GPU de datacenter.

El modelo es relevante ahora porque la traducción automática de alta calidad en local sigue siendo un caso de uso muy demandado en entornos con requisitos de privacidad o latencia, y porque la licencia Apache 2.0 facilita su integración comercial sin las restricciones de otros modelos de traducción propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante en la informacion disponible) |
| Parametros totales | 7.504.568.320 (~7,5 B) |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa -c 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | mas de 100 (zh, en, es, fr, de, ja, ko, ar, hi, ru, pt, it, y muchos mas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (tencent/Hy-MT3-7B) más allá de que es un transformer denso de ~7,5 mil millones de parámetros especializado en traducción. No se especifican en la documentación proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Se trata de una cuantización, no de un reentrenamiento, por lo que las características de entrenamiento corresponden al modelo original de Tencent.

La innovación técnica destacable de esta distribución es el proceso de cuantización llevado a cabo por Xylolabs: los niveles Q6_K, Q5_K_M, Q4_K_M y Q4_K_S se generaron con Full-Hessian Block-OBS combinado con Intra-Block GPTQ, y se publica una importance matrix (`Hy-MT3-7B.imatrix`, 10,07 MB) empleada para los niveles cuantizados. Además, se documenta el token EOS como 127960 (end-of-turn) y se recomienda usar llama.cpp versión `5a09582d80600fb5b0a8966e870061bddc8a3732` o superior, con soporte `--jinja` para plantillas de chat.

## Capacidades

- Traducción automática multilingüe entre más de 100 idiomas, incluyendo pares poco comunes (cebuano, waray, yidis, gaélico escocés, etc.).
- Generación de texto conversacional (tag `conversational`), con plantilla de chat nativa.
- Salida controlada: el modelo responde solo con la traducción cuando se le instruye, sin explicaciones adicionales.
- Soporte de instrucciones en lenguaje natural para especificar idioma destino y estilo.
- Funcionamiento en CPU, CUDA y Metal mediante llama.cpp.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Traducción de documentación técnica en local: con Q4_K_M (4,62 GB) se puede desplegar en una estación de trabajo sin GPU y traducir manuales o READMEs manteniendo la privacidad de los datos.
- Localización de aplicaciones multilingües: el modelo cubre más de 100 idiomas, lo que permite generar cadenas de interfaz para mercados poco habituales (cebuano, jemer, birmano) sin depender de servicios en la nube.
- Atención al cliente multilingüe: integrado en un servidor llama.cpp con `-c 8192`, puede traducir conversaciones multi-turno entre agentes y clientes en tiempo real.
- Traducción de contenido editorial: la métrica chrF++ de ~43,8 sobre WMT24++ indica calidad consistente; útil para pre-traducir artículos que luego revisa un editor humano.
- Procesamiento por lotes en pipelines de datos: el formato GGUF y la compatibilidad con llama.cpp permiten ejecutar traducciones masivas en CPU con cuantizaciones Q2_K o Q3_K_M para ahorrar memoria.
- Investigación en traducción automática de bajos recursos: permite experimentar con pares de idiomas poco representados sin coste de API.
- Sistemas embebidos o edge: la versión Q2_K (3,01 GB) puede caber en dispositivos con poca RAM, habilitando traducción offline.

## Benchmarks y rendimiento

Los datos publicados por Xylolabs miden la fidelidad de la cuantización (divergencia KL frente a BF16) y la calidad de traducción (chrF++ sobre 200 segmentos WMT24++ por dirección).

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | chrF++ |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 7,98 GB | 0,003794 | 0,002879 | 0,006260 | 43,69 |
| Q6_K | 6,16 GB | 0,008636 | 0,004969 | 0,011686 | 43,74 |
| Q5_K_M | 5,37 GB | 0,017033 | 0,009475 | 0,023824 | 43,79 |
| Q4_K_M | 4,62 GB | 0,041989 | 0,033675 | 0,058861 | 43,83 |
| Q4_K_S | 4,40 GB | 0,043985 | 0,037175 | 0,062311 | 43,77 |
| IQ4_XS | 4,17 GB | 0,079126 | 0,051231 | 0,116065 | 43,73 |
| Q3_K_M | 3,79 GB | 0,184679 | 0,112487 | 0,234513 | 43,81 |
| Q2_K | 3,01 GB | 0,550986 | 0,296734 | 0,564730 | 43,42 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para el modelo base.

## Requisitos de hardware

- VRAM estimada: desde ~3,5 GB para Q2_K hasta ~8,5 GB para Q8_0, incluyendo overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB o superior para Q8_0; RTX 4060 8 GB para Q4_K_M; cualquier GPU con 4 GB para Q3_K_M o menor.
- Cabe en GPU de consumo: sí, todas las cuantizaciones caben en tarjetas de 8 GB o menos salvo Q8_0, que requiere ~10 GB para contexto amplio.
- Despliegue: llama.cpp (`llama-server`, `llama-completion`), con soporte CUDA, Metal y CPU. Compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y la cuantización.
- Requiere llama.cpp build `5a09582d80600fb5b0a8966e870061bddc8a3732` o posterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT3-7B-GGUF | ~7,5 B | no disponible | >100 | Apache 2.0 | GGUF |
| NLLB-200 (Meta) | 600 M – 54 B | 512 tokens | 200 | CC-BY-NC 4.0 | PyTorch |
| M2M-100 (Meta) | 418 M – 12 B | 1024 tokens | 100 | MIT | PyTorch |
| SeamlessM4T (Meta) | ~2,3 B | no disponible | ~100 | CC-BY-NC 4.0 | PyTorch |

Hy-MT3-7B-GGUF destaca por su licencia Apache 2.0 (permite uso comercial, a diferencia de NLLB y SeamlessM4T) y por su empaquetado GGUF listo para llama.cpp, aunque no se dispone de datos comparativos de calidad frente a estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos específicos del modelo base en la información disponible; como todo modelo entrenado con datos web, es probable que herede sesgos de género, culturales y geográficos.
- Riesgo de alucinación inherente a los modelos generativos; en traducción puede producir contenido no presente en el original, especialmente en cuantizaciones bajas (Q2_K muestra KL de 0,55, muy superior al resto).
- La cuantización Q2_K degrada notablemente la fidelidad (KL ~0,55) y debe evitarse en producción salvo extrema restricción de recursos.
- El contexto máximo no está documentado; el ejemplo oficial usa 8192 tokens, por lo que textos más largos requerirán segmentación.
- Aunque cubre más de 100 idiomas, la calidad puede variar significativamente entre pares; los idiomas de bajos recursos (cebuano, waray, gaélico) probablemente tengan menor calidad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `NOTICE` y `LICENSE.txt` del repositorio para cumplir con las atribuciones.
- Requiere una versión específica de llama.cpp; versiones anteriores pueden no interpretar correctamente la plantilla de chat o el token EOS.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Repositorio del cuantizador (GitHub): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF/blob/main/BENCHMARKS.md
- llama.cpp: https://github.com/ggerganov/llama.cpp
