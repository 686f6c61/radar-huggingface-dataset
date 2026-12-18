# reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF

## Resumen

Qwen3.5-2B-CyberSec-GGUF es la exportacion en formato GGUF del checkpoint Qwen3.5-2B-CyberSec, un modelo de 1.942.653.248 parametros (~2B) afinado para instrucciones de ciberseguridad por el usuario reaperdoesntknow. El modelo base registrado es unsloth/Qwen3.5-2B y el ajuste se asocia al Trendyol Cybersecurity Instruction Tuning Dataset. La release se publica bajo licencia Apache-2.0 y esta pensada para inferencia local con runtimes compatibles con llama.cpp.

Su relevancia practica reside en que ofrece un checkpoint especializado en seguridad ofensiva y defensiva en un tamano que cabe en CPU o en GPU de consumo, con tres niveles de cuantizacion (BF16, Q8_0 y Q4_K_M) para ajustar fidelidad frente a huella de memoria. No obstante, el autor no publica resultados de benchmarks, evaluaciones de seguridad ni informes de regresion, por lo que la calidad debe validarse localmente antes de cualquier uso en produccion.

El repositorio ocupa 8.0 GB e incluye tambien un proyector multimodal BF16 (mmproj), aunque la propia model card advierte de que no existe una prueba documentada de funcionamiento multimodal y recomienda verificar runtime, formato de prompt y ruta de imagen antes de asumir dicha capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-2B de la familia Qwen3.5; detalles de capas y atencion no publicados en la informacion proporcionada) |
| Parametros totales | 1.942.653.248 (~2B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (3.90 GB), Q8_0 (2.08 GB), Q4_K_M (1.31 GB); proyector multimodal BF16 (mmproj) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del checkpoint: se indica que deriva de unsloth/Qwen3.5-2B, de la familia Qwen3.5, y que el ajuste se asocia al Trendyol Cybersecurity Instruction Tuning Dataset. La model card menciona que la configuracion del modelo fuente incluye componentes de vision, lo que sugiere una arquitectura multimodal en el checkpoint original, pero no se documenta el tipo de atencion, el numero de capas ni la composicion exacta de los datos de entrenamiento.

No se especifican el numero de tokens de entrenamiento, si hubo RLHF, DPO u otras tecnicas de alineamiento, ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. La unica informacion operativa relevante es que la exportacion GGUF se realizo para ejecucion local con llama.cpp, con soporte de plantilla de chat mediante la opcion `--jinja`.

## Capacidades

- Generacion de texto conversacional en el dominio de ciberseguridad, segun la etiqueta `cybersecurity` y el dataset de ajuste.
- Instrucciones tecnicas relacionadas con seguridad (analisis, explicaciones, procedimientos), con la advertencia del autor de que las salidas pueden ser incorrectas o de doble uso.
- Posible soporte multimodal en el checkpoint fuente (componentes de vision en la configuracion), pero sin prueba documentada en esta release GGUF.
- Compatibilidad con runtimes llama.cpp y Ollama mediante archivos GGUF.
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso ni etiquetas think en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Evaluacion cualitativa local del checkpoint: comparar las salidas de BF16, Q8_0 y Q4_K_M en un mismo conjunto de prompts de seguridad para medir la perdida de calidad por cuantizacion antes de elegir un build.
- Experimentacion en CPU o GPU de consumo: desplegar Q4_K_M (1.31 GB) en portatiles o equipos sin GPU dedicada para probar respuestas sobre conceptos de ciberseguridad en un entorno aislado.
- Asistente de estudio de seguridad: usar el modelo como apoyo para explicar conceptos, revisar configuraciones o redactar notas tecnicas, siempre con revision humana de las salidas.
- Generacion de borradores de documentacion de seguridad: producir textos preliminares sobre politicas, checklists o descripciones de vulnerabilidades que luego se validan manualmente.
- Integracion en pipelines de analisis estatico como capa de explicacion: dado un hallazgo de un escáner, pedir al modelo una descripcion en lenguaje natural, sin ejecutar las recomendaciones generadas.
- Pruebas de robustez y red teaming de modelos pequenos: emplear el checkpoint como sujeto de pruebas para estudiar como un modelo de 2B ajustado en seguridad responde a prompts adversarios.
- Demo educativa de inferencia local con GGUF: mostrar en talleres como ejecutar un modelo cuantizado con `llama-cli` u Ollama usando la plantilla de chat `--jinja`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que esta release GGUF no incluye resultados de benchmark, regresion ni evaluacion de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.5-2 GB con Q4_K_M (archivo de 1.31 GB), en torno a 2.5-3 GB con Q8_0 (2.08 GB) y alrededor de 4.5-5 GB con BF16 (3.90 GB), considerando margen para contexto y overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM para Q4_K_M (por ejemplo, GTX 1650, RTX 3050, RTX 4060); Q8_0 y BF16 requieren 4-6 GB y son adecuadas en RTX 3060/4060 o superiores. En entornos de servidor, A100, H100 o L4 son sobradas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas para Q4_K_M; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ... --jinja`), Ollama (`ollama run hf.co/...:Q4_K_M`), y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-CyberSec-GGUF | ~2B (1.942.653.248) | no disponible | Ciberseguridad, GGUF cuantizado | Apache-2.0 | Hugging Face (GGUF) |
| unsloth/Qwen3.5-2B (base) | ~2B | no disponible | Modelo general Qwen3.5 | no disponible en la informacion | Hugging Face |
| reaperdoesntknow/Qwen3.5-2B-CyberSec (fuente) | ~2B | no disponible | Ciberseguridad, pesos originales | Apache-2.0 | Hugging Face |

La comparativa se limita a la propia linea de linaje del modelo, ya que la informacion proporcionada no incluye datos de rendimiento ni especificaciones de contextos que permitan contrastar con alternativas externas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion puede alterar la calidad y el comportamiento respecto al checkpoint fuente; no hay informe de regresion que cuantifique esa perdida.
- Ausencia total de benchmarks, evaluaciones de seguridad o informes de regresion publicados con esta release.
- Riesgo de alucinacion en instrucciones tecnicas de seguridad: el propio autor advierte de que las salidas pueden ser incorrectas, inseguras o de doble uso.
- No ejecutar comandos generados por el modelo sin revision y aislamiento previos.
- No usar el modelo como control de seguridad autoritativo ni como tomador de decisiones en produccion.
- Soporte multimodal no verificado: existe un archivo mmproj BF16, pero no hay prueba documentada; hay que validar proyector, formato de prompt, version del runtime y ruta de imagen.
- Idiomas soportados no declarados; no se garantiza cobertura multilingue.
- Longitud de contexto no documentada, lo que impide planificar cargas con ventanas largas.
- Aunque la licencia es Apache-2.0 (permisiva para uso comercial), el dominio de ciberseguridad y el posible doble uso de las salidas exigen revision legal y de politicas internas antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Checkpoint fuente: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec
- Modelo base registrado: https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset de ajuste: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Coleccion CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
