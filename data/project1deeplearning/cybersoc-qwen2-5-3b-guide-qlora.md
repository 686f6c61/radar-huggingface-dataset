# project1deeplearning/cybersoc-qwen2.5-3b-guide-qlora

## Resumen

CyberSOC AI Qwen GUIDE adapter es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen/Qwen2.5-3B-Instruct, desarrollado por el equipo project1deeplearning. Su objetivo es asistir en el triaje de alertas de un centro de operaciones de seguridad (SOC) en el contexto de una investigación académica, tomando como referencia 6.000 incidentes de entrenamiento del conjunto GUIDE.

El adaptador se distribuye como pesos PEFT en formato safetensors, con un tamaño de repositorio de aproximadamente 0,1 GB. No es un modelo autónomo: requiere cargar primero Qwen2.5-3B-Instruct en una revisión concreta y aplicar después el adaptador mediante la librería PEFT.

Su relevancia es limitada y experimental: no cuenta con descargas ni interacciones, la validación contiene duplicados respecto al entrenamiento (111 textos presentes en ambos conjuntos) y el autor recomienda explícitamente revisar las clasificaciones antes de usarlas. Está pensado como ayuda experimental de triaje, no como sistema de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA sobre transformer Qwen2.5-3B-Instruct |
| Parametros totales | No disponible (adaptador); modelo base de 3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA (entrenamiento); cuantizaciones del base no especificadas |
| Idiomas soportados | No disponible |
| Licencia | qwen-research-license (license: other) |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA entrenado con QLoRA sobre el modelo base Qwen/Qwen2.5-3B-Instruct, fijado en la revisión `aa8e72537993ba99e69dfaafa59ed015b17504d1`. El adaptador se carga con PEFT después de instanciar el modelo base. No se dispone de información sobre rangos LoRA, módulos objetivo, hiperparámetros de cuantización ni detalles internos del base.

El entrenamiento se realizó con QLoRA sobre 6.000 incidentes de entrenamiento del conjunto GUIDE durante una época, en una GPU Tesla T4. La revisión del conjunto evaluado es `d8fa231cf1f0ac40230582742d737c03956efb91`. El autor indica que el split de validación contenía 111 textos distintos que también estaban presentes en el entrenamiento, lo que introduce fuga de datos y reduce la fiabilidad de las métricas. No consta información sobre RLHF, DPO ni procesos de alineación adicionales.

## Capacidades

- Generación de texto orientada al triaje de alertas de seguridad (SOC) a partir de incidentes del conjunto GUIDE.
- Asistencia a la clasificación de alertas, condicionada a revisión humana según el propio autor.
- Capacidades heredadas del modelo base Qwen2.5-3B-Instruct (generación, razonamiento, código) no documentadas ni evaluadas en el adaptador.
- Soporte de tool calling / function calling: no documentado para el adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles en la ficha.
- Capacidades especiales (thinking mode, visión, audio): ninguna documentada.

## Casos de uso

- Triaje experimental de alertas SOC en investigación académica: el adaptador clasifica incidentes GUIDE para estudiar cómo se comporta un modelo pequeño ajustado en tareas de seguridad.
- Asistencia como borrador de clasificación: el analista revisa manualmente las salidas, tal como advierte el autor, para priorizar alertas en un entorno controlado.
- Evaluación de QLoRA sobre modelos de 3B en GPUs de gama media (T4): sirve como caso de estudio reutilizable de ajuste eficiente en parámetros.
- Reproducción de experimentos: con las revisiones concretas del modelo base y del dataset publicadas, permite replicar el entrenamiento en un entorno tipo T4.
- Prototipo de pipelines de triaje asistido por LLM en entornos de laboratorio o docencia de seguridad.
- Comparación metodológica: base para estudiar el efecto de la fuga de datos en validación (111 textos duplicados) al ajustar adaptadores LoRA.

## Benchmarks y rendimiento

El autor remite a `qwen_qlora_test.json` para resultados agregados, pero no se han publicado valores concretos en la información disponible. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: el modelo base Qwen2.5-3B-Instruct en precisión de 16 bits requiere aproximadamente 6-8 GB de VRAM; el adaptador de 0,1 GB añade una carga marginal.
- GPU recomendadas: Tesla T4 (usada en entrenamiento), NVIDIA A100, H100, RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 y tarjetas con 8 GB o más en 16 bits; en cuantizaciones de 4 bits del base cabría en GPUs de 4-6 GB (estimación, no verificada por el autor).
- Opciones de despliegue: carga con la librería PEFT sobre transformers; el formato del adaptador no es GGUF, por lo que no es directamente compatible con llama.cpp u Ollama sin fusionar el adaptador con el base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberSOC Qwen2.5-3B GUIDE (este) | Adaptador LoRA sobre Qwen2.5-3B | Base 3B + adaptador | No disponible | qwen-research-license | HF, 0 descargas |
| Qwen2.5-3B-Instruct (base) | Modelo completo | 3B | No disponible en la ficha | qwen-research-license | HF oficial |
| Otros adaptadores LoRA de triaje SOC | Adaptador LoRA | Variable | No disponible | Variable | no disponible |

No se dispone de datos de rendimiento del adaptador frente al modelo base ni frente a alternativas, por lo que la comparativa queda limitada a especificaciones de distribución y licencia.

## Limitaciones y advertencias

- Fuga de datos en validación: 111 textos del conjunto de validación aparecen también en entrenamiento, lo que invalida cualquier métrica optimista.
- Herramienta experimental: el autor la presenta como ayuda de triaje y exige revisión humana de las clasificaciones.
- Licencia Qwen Research License: restricciones para uso comercial; revisar LICENSE y Notice antes de cualquier despliegue.
- No disponible información sobre sesgos, idiomas, ventana de contexto ni comportamiento fuera del dominio GUIDE.
- Disponibilidad nula: 0 descargas y 0 likes en el momento de la ficha; sin mantenimiento conocido.
- Alucinaciones: no evaluadas; en tareas de seguridad, una clasificación errónea puede tener consecuencias operativas.
- Dependencia de revisiones exactas del base y del dataset; usar otras versiones puede romper la reproducibilidad.
- No compatible directamente con runtimes GGUF/Ollama sin fusionar adaptador y base.

## Enlaces

- Hugging Face: https://huggingface.co/project1deeplearning/cybersoc-qwen2.5-3b-guide-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo base (revisión fijada): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/tree/aa8e72537993ba99e69dfaafa59ed015b17504d1
- Archivos referenciados en la model card: `run.json`, `qwen_qlora_test.json`, `LICENSE`, `Notice` (ubicados en el repositorio enlazado)
