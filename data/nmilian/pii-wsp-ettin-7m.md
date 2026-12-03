# nmilian/pii-wsp-ettin-7m

## Resumen

pii-wsp-ettin-7m es un modelo de deteccion de informacion personal identificable (PII), informacion sanitaria protegida (PHI) y datos de tarjetas de pago (PCI) desarrollado por el usuario de Hugging Face nmilian. Se obtiene comprimiendo el modelo base kalyan-ks/ettin-17m-nemotron-pii (16,89 M de parametros, 33 MB) hasta 6,93 M de parametros (6,69 MB) mediante una tecnica sin gradientes denominada Weight-Space Programming, inspirada en el trabajo de Takehi et al. (2026). El resultado es un modelo de token-classification que mantiene un F1 micro de 96,13 sobre las 35 entidades PII de alto riesgo en un conjunto de test sellado de 20.000 documentos del dataset nvidia/Nemotron-PII.

La relevancia practica del modelo reside en su diseno para ejecutarse nativamente en CPU como binario Rust autonomo basado en candle, sin runtime de Python, con una latencia mediana de aproximadamente 37 ms por documento en una CPU x86-64 de 6 nucleos y un arranque en frio de unos 55 ms. Esto lo hace adecuado para pipelines de redaccion de datos sensibles en entornos con recursos limitados o donde no se desea desplegar infraestructura GPU.

La arquitectura subyacente es ModernBERT (heredada del modelo base Ettin de 17 M), con 7 capas y una cabeza NER de 107 filas BIO que cubre 55 entidades. El repositorio incluye tres variantes cuantizadas (flagship Q8, lossless Q8 y ultra Q4/Q8) con el mismo tokenizer compactado de 639 KB, todas bajo licencia MIT y orientadas exclusivamente al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (7 capas) con cabeza de token-classification NER (107 filas BIO) |
| Parametros totales | 6.965.418 (variante flagship); 9.056.107 (lossless-9m); 6.930.923 (ultra-5mb) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 por fila (Q8), INT4 group-32 para embeddings + INT8 backbone (Q4/Q8), SVD de rango 32 en cola de embeddings |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (U8 con offset +128 y escalas F16 por fila; empaquetado de nibbles para INT4) |

## Arquitectura y entrenamiento

El modelo parte de kalyan-ks/ettin-17m-nemotron-pii, un transformer ModernBERT de 7 capas y 16,89 M de parametros en el que el 76,3% del peso (12,89 M) corresponde a la matriz de embeddings (tok_embeddings [50368, 256]) y solo 4,00 M a las capas transformer y la cabeza NER. La compresion se realizo sin descenso de gradiente, sin fine-tuning y sin fuga de datos del split de test, usando unicamente el split de entrenamiento para estadisticas de tokens y auditorias.

La primera etapa consistio en poda geometrica del vocabulario alcanzable: el modelo espera entradas pre-tokenizadas por palabras y puntuacion, lo que deja 30.604 de las 50.368 entradas del vocabulario matematicamente inalcanzables. Al podar esas filas y compactar el DAG de merges BPE (de 50.009 a 19.405 merges) se redujo el total de parametros un 46,4% y el tokenizer.json un 82% (de 3,5 MB a 639 KB) con una diferencia maxima de logits de 0,00e+00. La segunda etapa aplico una factorizacion hibrida: los IDs 0..10239 conservan embeddings exactos de 256 dimensiones y los IDs 10240..19763 se factorizan como SVD ponderada de rango 32, sin tabla de remapeo en tiempo de ejecucion. Finalmente se aplico cuantizacion INT8 por fila almacenada como U8 con offset +128 y escalas F16, con una perdida de F1 de entre 0,06 y 0,08 puntos porcentuales. Se preservaron las 107 filas del clasificador BIO (27k parametros) para que entidades no core compitan limpiamente contra las PII core.

## Capacidades

- Deteccion y clasificacion de PII, PHI y PCI en texto en ingles mediante etiquetado BIO a nivel de token.
- Cobertura de 35 entidades PII de alto riesgo en la variante flagship y de las 55 entidades completas en la variante lossless-9m.
- Redaccion a nivel de caracter con un F1 de 98,97 en la variante flagship.
- Ejecucion nativa en CPU mediante binario Rust autonomo con candle, sin dependencia de Python.
- Inferencia de baja latencia (aproximadamente 37 ms por documento en CPU de 6 nucleos) y arranque en frio de unos 55 ms.
- Tres variantes de despliegue con distinto equilibrio entre tamano, cobertura de entidades y precision.
- No dispone de soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Redaccion de datos en pipelines de ingesta: el modelo puede integrarse como paso previo al almacenamiento para enmascarar nombres, direcciones, numeros de tarjeta y otros identificadores en documentos en ingles, con un F1 de redaccion a nivel de caracter del 98,97%.
- Cumplimiento normativo en entornos sin GPU: al ejecutarse como binario Rust autonomo en CPU, permite desplegar deteccion de PII en contenedores ligeros o entornos air-gapped donde no hay aceleradores disponibles.
- Procesamiento de registros sanitarios: la cobertura de entidades PHI y la variante lossless-9m con las 55 entidades permiten anonimizar historiales clinicos en ingles antes de su analisis secundario.
- Filtrado de datos para entrenamiento de modelos: el modelo puede actuar como clasificador de tokens para eliminar informacion personal de corpus antes de usarlos en el preentrenamiento o fine-tuning de otros modelos.
- Enmascaramiento en logs y trazas de aplicaciones: con una latencia de decenas de milisegundos por documento, es viable aplicarlo en linea sobre registros de aplicacion antes de su escritura en sistemas de observabilidad.
- Procesamiento por lotes de documentacion empresarial: la variante ultra-5mb (5,44 MB) permite empaquetar el modelo en imagenes de contenedor minimas para trabajos batch de redaccion sobre grandes volumenes de texto.
- Preprocesamiento para analitica de datos: la deteccion de entidades permite tokenizar y sustituir identificadores antes de alimentar pipelines de analitica o modelos de lenguaje, reduciendo el riesgo de exposicion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test sellado de nvidia/Nemotron-PII (20.000 documentos: test[10000:20000] US y test[60000:70000] internacional; 93.834 spans Core-35 y 170.703 spans All-55). No verificados de forma independiente.

| Metrica | Flagship Q8 (6,93 M) | Lossless Q8 (9,06 M) | Ultra Q4/Q8 (6,93 M) | Base ettin-17m (BF16) |
|---|---|---|---|---|
| Core-35 Micro F1 | 96,13 | 96,44 | 94,96 | 96,50 |
| Core-35 Char F1 | 98,97 | 99,09 | 98,74 | 99,10 |
| All-55 Micro F1 | 92,00 | 92,50 | 90,60 | 92,63 |
| Precision (Core-35) | 95,96 | No disponible | No disponible | No disponible |
| Recall (Core-35) | 96,31 | No disponible | No disponible | No disponible |
| Tamano de pesos | 6,69 MB | 8,72 MB | 5,44 MB | 33,0 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo de despliegue principal, que es CPU; el modelo esta disenado para ejecutarse en memoria RAM con un footprint de pesos de entre 5,44 MB y 8,72 MB segun variante.
- GPU recomendadas: no se especifican; el modelo esta optimizado para CPU x86-64 y no requiere acelerador.
- Cabe en GPU consumer: si, por su tamano cualquier GPU consumer puede alojarlo, aunque el objetivo declarado es la ejecucion en CPU.
- Opciones de despliegue: binario Rust autonomo basado en candle (soporte nativo), con scripts de evaluacion en Python disponibles en el repositorio; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 37 ms de mediana por documento en una CPU x86-64 de 6 nucleos y unos 55 ms de arranque en frio, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Core-35 Micro F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pii-wsp-ettin-7m (flagship) | 6,93 M | No disponible | 96,13 | MIT | Hugging Face |
| pii-wsp-ettin-7m (lossless-9m) | 9,06 M | No disponible | 96,44 | MIT | Hugging Face |
| kalyan-ks/ettin-17m-nemotron-pii | 16,89 M | No disponible | 96,50 | No disponible | Hugging Face |
| pii-wsp-ettin-7m (ultra-5mb) | 6,93 M | No disponible | 94,96 | MIT | Hugging Face |

No se dispone de datos de otros modelos de deteccion de PII comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se ha validado su rendimiento en otros idiomas.
- No anade precision sobre el modelo base ettin-17m: toda la capacidad semantica de reconocimiento de PII proviene del backbone transformer preentrenado de 4,00 M de parametros.
- La variante ultra-5mb pierde aproximadamente 1,2 puntos de F1 Core-35 respecto al modelo base, por lo que no es adecuada para escenarios que exijan maxima precision.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El modelo espera entradas pre-tokenizadas por palabras y puntuacion, lo que condiciona el preprocesamiento y puede afectar al rendimiento con texto mal formateado.
- Riesgo de alucinacion y falsos positivos en entidades no core (fechas, nombres de empresa, ciudades, URLs), aunque se preservaron las filas del clasificador BIO para mitigarlo.
- No se especifica la longitud de contexto soportada, lo que limita la planificacion de despliegues con documentos largos.
- La licencia MIT permite uso comercial, pero el modelo base del que deriva tiene licencia no especificada en la informacion disponible, lo que conviene verificar antes de un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nmilian/pii-wsp-ettin-7m
- Modelo base: https://huggingface.co/kalyan-ks/ettin-17m-nemotron-pii
- Dataset: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Repositorio con codigo Rust CLI, scripts de Weight-Space Programming y harness de evaluacion: https://github.com/nelsonmilian/pii-wsp
- Articulo sobre Weight-Space Programming (Takehi et al., 2026): https://rikiyat.github.io/blog/weight-space-programming/
- Repositorio de candle: https://github.com/huggingface/candle
