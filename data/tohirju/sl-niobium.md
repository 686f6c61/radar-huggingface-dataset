# Tohirju/sl-niobium

## Resumen
sl-niobium es un modelo de lenguaje publicado por el usuario Tohirju en Hugging Face bajo acceso restringido (gated). Los metadatos del repositorio lo etiquetan con la arquitectura `qwen3_5_text`, lo que indica que se trata de un derivado o ajuste sobre la familia Qwen 3.5 en su variante exclusivamente de texto, con un total de 8.953.803.264 parametros almacenados en pesos safetensors. El tamano del repositorio, 17,9 GB, es coherente con un modelo de aproximadamente 9.000 millones de parametros en precision de 16 bits.

El modelo no dispone de pipeline declarado, idiomas documentados ni resultados de benchmarks publicados en la informacion disponible. La licencia figura como "other", lo que obliga a revisar los terminos especificos del repositorio antes de cualquier uso, y el acceso requiere aceptar condiciones en la plataforma. Su relevancia actual es limitada desde el punto de vista de la evaluacion tecnica: sin model card sustantiva ni datos de entrenamiento, solo puede caracterizarse por sus metadatos estructurales.

Esta ficha se limita, por tanto, a describir lo que los metadatos permiten afirmar con rigor y marca explicitamente como no disponible todo aquello que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer decoder-only, variante de texto de Qwen 3.5; detalles no disponibles) |
| Parametros totales | 8.953.803.264 (aprox. 8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no detallados en la informacion disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La etiqueta de arquitectura `qwen3_5_text` sugiere una base Qwen 3.5 en configuracion solo texto, es decir, un transformer decoder-only sin torre de vision. El numero de parametros, 8,95 mil millones, encaja con la clase de tamano intermedia habitual en esta familia, pero no se ha publicado informacion sobre numero de capas, dimension oculta, cabezas de atencion, tipo de atencion (completa, lineal o hibrida), vocabulario ni uso de mezcla de expertos.

Tampoco hay datos sobre el corpus de entrenamiento: no se indica el volumen de tokens, la composicion del dataset, la mezcla de idiomas ni si se aplicaron fases de ajuste supervisado, RLHF o DPO. Se desconoce si el modelo es un ajuste fino (fine-tune), un destilado o un entrenamiento desde cero, y no se documenta ninguna innovacion tecnica adicional como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades
- Generacion de texto autoregresiva: capacidad deducible de la arquitectura, sin evaluacion publicada.
- Razonamiento y conocimiento general: no verificado; no hay benchmarks ni ejemplos en la model card.
- Generacion de codigo y matematicas: no verificado.
- Tool calling / function calling: no disponible; no se documenta soporte de plantillas de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas en los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible; la variante es explicitamente de texto.

## Casos de uso
- Evaluacion interna de modelos derivados de Qwen 3.5: el modelo puede servir para comparar, en un entorno controlado, como se comporta un ajuste de ~9.000 millones de parametros frente a la base original, siempre que se obtenga acceso al repositorio.
- Prototipado de asistentes conversacionales en local: con 8,95 mil millones de parametros y pesos safetensors, es viable cargarlo en una GPU de 24 GB en cuantizacion de 8 bits o 4 bits para experimentar con generacion de texto multi-turno, aunque la calidad real debe medirse empiricamente.
- Investigacion sobre fine-tuning: su tamano permite ajustes con LoRA en una sola GPU de gama alta, lo que lo hace util como banco de pruebas para experimentos de adaptacion de dominio.
- Generacion de texto en pipelines internos sin requisitos estrictos de latencia: al no haber datos de throughput, solo es recomendable en flujos por lotes donde la velocidad no sea critica.
- Base para destilacion o generacion de datos sinteticos: un modelo de este tamano puede emplearse para producir corpus sinteticos en tareas acotadas, previa validacion de la calidad de sus salidas.
- Estudio de licencias y gobernanza de modelos: el caso resulta util para analizar como se comporta un repositorio con licencia "other" y acceso gated en flujos de aprovisionamiento automatizado, ya que obliga a gestionar aceptacion de terminos antes de la descarga.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en FP16/BF16: aproximadamente 18 GB solo para pesos, mas cache KV y activaciones; en la practica requiere 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 9-10 GB de pesos, con margen adicional para contexto.
- VRAM estimada en cuantizacion de 4 bits: en torno a 5-6 GB de pesos, aunque no se publican pesos GGUF en el repositorio.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para servicio en precision completa; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090 y RTX 4080 como minimo practico en cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB en 8 bits y en tarjetas de 12-16 GB si se generan cuantizaciones de 4 bits a partir de los safetensors.
- Opciones de despliegue: vLLM o TGI para servir en precision reducida, transformers como via directa, y llama.cpp u Ollama solo si se convierten los pesos a GGUF (no incluidos en el repositorio).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sl-niobium (Tohirju) | 8,95 B | no disponible | other | Gated en Hugging Face |
| Qwen 3.5 (variante de texto equivalente) | no disponible en la informacion | no disponible | no disponible | no disponible |
| Llama 3.1 8B | 8,03 B | 128.000 tokens | licencia comunitaria Llama 3.1 | Publico |
| Mistral 7B v0.3 | 7,25 B | 32.000 tokens | Apache 2.0 | Publico |

La comparacion con Llama 3.1 8B y Mistral 7B se ofrece solo como referencia de clase de tamano; no implica equivalencia de rendimiento, ya que sl-niobium no publica evaluaciones. No se dispone de datos verificables sobre la variante base de Qwen 3.5 en la informacion proporcionada.

## Limitaciones y advertencias
- Ausencia total de model card sustantiva: no hay informacion sobre datos de entrenamiento, sesgos, alineacion ni evaluaciones, lo que impide estimar su comportamiento en produccion.
- Riesgo de alucinacion desconocido: sin benchmarks ni pruebas de factualidad, no puede recomendarse para tareas que exijan precision.
- Idiomas no declarados: no es posible confirmar soporte de castellano ni de otras lenguas.
- Contexto no documentado: planificar aplicaciones con ventanas largas es arriesgado sin conocer la longitud maxima efectiva.
- Licencia "other": los terminos pueden restringir el uso comercial, la redistribucion o el uso como base para otros modelos; es obligatorio leerlos antes de desplegar.
- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que complica la automatizacion de descargas y la integracion en CI/CD.
- Sin cuantizaciones publicadas: habra que generarlas internamente y validar su degradacion.
- Cero descargas y cero likes en el momento de la consulta: no existe evidencia de uso comunitario ni de validacion externa.
- Procedencia poco documentada: conviene verificar la identidad del autor y la trazabilidad de los pesos antes de usarlos en entornos sensibles.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Tohirju/sl-niobium
