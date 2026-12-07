# Tharun007/TaxGPT-131M

## Resumen

TaxGPT-131M es un modelo de lenguaje decoder-only de 131,3 millones de parámetros entrenado desde cero por el autor independiente Tharun007 sobre un corpus de texto regulatorio centrado en GST (Goods and Services Tax, el impuesto indio sobre bienes y servicios) y materia fiscal. No se trata de un ajuste fino de GPT-2: el autor indica explícitamente que el entrenamiento parte de inicialización aleatoria, aunque reutiliza el tokenizador BPE de GPT-2 con un vocabulario de 50.257 tokens.

El modelo sigue una arquitectura transformer clásica tipo GPT, con 13 capas, dimensión oculta de 768, 12 cabezas de atención, activación GELU, atención causal escalada y weight tying entre la matriz de embeddings y la capa de salida. La longitud de contexto es de 1.024 tokens, un valor reducido para los estándares actuales, coherente con su escala y con su orientación a experimentación.

Su relevancia es acotada y de nicho: sirve como banco de pruebas para investigar modelado de lenguaje sobre dominios regulatorios especializados con recursos computacionales mínimos, y como ejemplo de entrenamiento from scratch en un dominio vertical. Con 10 descargas y 1 like en el momento de la consulta, es un artefacto de investigación de autor individual, no un modelo listo para producción. El checkpoint publicado corresponde al paso 11.250 con una pérdida de validación de 2,7641.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT), atención causal escalada |
| Parametros totales | 131.497.728 (≈131,3 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors en precisión original; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (la model card no declara idiomas; el corpus es fiscal/GST, presumiblemente inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Otros datos técnicos declarados: 13 capas, hidden size 768, 12 cabezas de atención, vocabulario de 50.257 tokens, tokenizador GPT-2 BPE, activación GELU, weight tying activado. Tamaño del repositorio: 1,7 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only convencional con atención causal de producto escalar escalado, sin mecanismos híbridos (no hay SSM, ni atención lineal, ni decodificación especulativa). La configuración de 13 capas y 768 dimensiones ocultas con 12 cabezas produce una cabeza de 64 dimensiones, relación estándar en modelos de esta escala. El weight tying reduce el recuento efectivo de parámetros al compartir la matriz de embeddings de entrada con la proyección de salida, práctica habitual para mejorar la eficiencia en modelos pequeños.

El entrenamiento se realizó desde cero sobre un corpus de texto regulatorio de GST y materia fiscal, no sobre un corpus generalista. El autor reporta como mejor checkpoint el paso 11.250 con pérdida de validación de 2,7641. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado posterior al preentrenamiento. Tampoco se detallan la mezcla de datos, el hardware utilizado ni la duración del entrenamiento.

## Capacidades

- Generación de texto autoregresiva en el dominio fiscal y de GST, con continuación de texto y modelado de lenguaje genérico a pequeña escala.
- Capacidad limitada de razonamiento y respuesta a preguntas sobre terminología fiscal, condicionada por el corpus de entrenamiento y por el tamaño del modelo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.
- No se documenta capacidad multilingüe; la model card no declara idiomas soportados.
- No dispone de modo thinking, visión, audio ni otras modalidades.
- No se documenta modo de chat ni plantilla de conversación; es un modelo base de continuación de texto, no un modelo instruido.

## Casos de uso

- Investigación en modelado de lenguaje de dominio: servir como línea base de 131 M parámetros para experimentos de preentrenamiento sobre corpus regulatorios, comparando curvas de pérdida y estrategias de tokenización con el tokenizador GPT-2 BPE.
- Experimentos de tokenización en dominios especializados: evaluar cómo se comporta un vocabulario GPT-2 generalista sobre terminología fiscal y si conviene construir un vocabulario específico del dominio.
- Generación de borradores de texto fiscal para revisión humana: producir fragmentos de documentación interna o material de formación sobre GST que un revisor cualificado valida después, nunca como salida final.
- Aumento de datos sintéticos para clasificadores fiscales: generar variaciones de texto regulatorio para ampliar datasets de entrenamiento de modelos de clasificación de consultas tributarias.
- Pruebas de despliegue en entornos con recursos muy limitados: validar pipelines de inferencia (llama.cpp, contenedores CPU-only, dispositivos de borde) con un modelo que ocupa del orden de 0,5 GB en fp16.
- Docencia y divulgación: ilustrar el ciclo completo de entrenamiento from scratch de un transformer, desde la tokenización hasta la evaluación por pérdida de validación, con un artefacto reproducible y de licencia permisiva.
- Evaluación de riesgos de alucinación en dominios regulados: estudiar empíricamente cómo un modelo pequeño entrenado en un corpus normativo genera afirmaciones plausibles pero incorrectas, como base para diseñar salvaguardas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación reportado por el autor es la pérdida de validación del mejor checkpoint (paso 11.250): 2,7641. No hay resultados de MMLU, HumanEval, GSM8K ni de evaluaciones específicas del dominio fiscal, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,26 GB solo para pesos (131,5 M × 2 bytes), más overhead de activaciones y caché KV; en la práctica, alrededor de 0,5-1 GB con contexto completo de 1.024 tokens.
- En fp32: aproximadamente 0,53 GB para pesos, alrededor de 1-1,5 GB en ejecución.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs con 4 GB de VRAM o en CPU.
- GPU de datacenter (A100, H100) innecesarias para inferencia; solo tendrían sentido para reentrenar el modelo.
- Opciones de despliegue: Al no publicarse pesos en GGUF, llama.cpp y Ollama requerirían conversión previa desde safetensors. Es viable con PyTorch + Transformers, y con vLLM o TGI tras configurar el modelo (soporte no verificado en la información disponible).
- Latencia y throughput: no disponibles. Por escala, se espera inferencia en tiempo real o superior en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TaxGPT-131M | 131,3 M | 1.024 | MIT | Hugging Face (10 descargas) | Entrenado from scratch en corpus GST/fiscal; sin benchmarks publicados |
| GPT-2 small | 124 M | 1.024 | MIT | Hugging Face, ampliamente distribuido | Entrenado en corpus generalista web; tokenizador idéntico; benchmarks públicos disponibles |
| GPT-Neo 125M | 125 M | 2.048 | MIT | Hugging Face | Entrenado con The Pile; contexto el doble; benchmarks públicos (GPT-Neo 125M reporta resultados en varios evals) |
| Pythia-160M | 160 M | 2.048 | Apache 2.0 | Hugging Face | Suite con checkpoints intermedios y estudios de escalado; benchmarks publicados |

La comparación relevante es por escala, no por rendimiento: no existen métricas publicadas de TaxGPT-131M que permitan situarlo frente a estas alternativas. Su ventaja diferencial es la especialización en dominio fiscal y la licencia MIT; su desventaja es la ausencia total de evaluación pública y de ecosistema de herramientas.

## Limitaciones y advertencias

- El propio autor advierte que el modelo no debe tratarse como fuente de asesoramiento legal o fiscal autoritativo; las normativas cambian y las salidas pueden contener alucinaciones o información desactualizada.
- Riesgo elevado de alucinación en un dominio donde los errores tienen consecuencias legales y económicas; cualquier salida requiere verificación por un profesional.
- Contexto de solo 1.024 tokens, insuficiente para documentos regulatorios completos o conversaciones multi-turno extensas.
- Modelo base sin ajuste por instrucciones ni por preferencias humanas: no sigue instrucciones de forma fiable ni mantiene formato conversacional.
- Corpus de entrenamiento presumiblemente en inglés y centrado en el régimen GST indio; no se declaran idiomas soportados ni cobertura de otras jurisdicciones fiscales.
- Sesgos desconocidos: no se documenta ninguna evaluación de sesgos, toxicidad o equidad.
- Sin benchmarks publicados: no es posible estimar su calidad frente a alternativas de la misma escala.
- Licencia MIT permite uso comercial y modificación sin restricciones, pero la ausencia de garantías y de evaluación hace desaconsejable su uso en producción sin una validación exhaustiva propia.
- Artefacto de investigación con adopción mínima (10 descargas): no hay comunidad, issues resueltos ni soporte del autor documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tharun007/TaxGPT-131M
- Perfil del autor: https://huggingface.co/Tharun007
- No se han encontrado en la información disponible papers, blogs, repositorios de código ni demos adicionales asociados al modelo.
