# RogueWeights/loom-keys-qwen4

## Resumen

RogueWeights/loom-keys-qwen4 es un repositorio de adaptadores lineales denominados Plato's Key (formato `.loomkey/`, guardados en Scaled FP16) creados por RogueWeights. Su función es conectar modelos host pequeños de código abierto, pertenecientes a familias y tokenizadores totalmente distintos entre sí, con el modelo destino `RogueWeights/loom-core-qwen4-lite` (configuración `Cut L04`, con `L01 PLE` a cero). El repositorio no es un modelo de lenguaje completo, sino un paquete de pesos auxiliares que actúa como puente entre representaciones.

Incluye tres adaptadores: uno para AllenAI `OLMo-2-0425-1B` (familia OLMo-2, tokenizador BPE de 100K, con tap en las capas `[0, 4, 9, 13]`, 96 MB), otro para Google `Gemma-3-1B-PT` (familia Gemma-3, SentencePiece de 262K, tap en `[0, 7, 15, 22]`, 54 MB) y otro para HuggingFace `SmolLM3-3B-Base` (familia SmolLM3, BPE tipo Llama-3 de 128K, tap en `[0, 10, 20, 30]`, 96 MB). El tamaño total del repositorio es de 0,3 GB y la librería declarada es `mlx`.

Su relevancia es de nicho y experimental: propone una arquitectura modular de IA en la que un modelo host pequeño puede canalizar su información hacia un modelo núcleo de otra familia mediante adaptadores ligeros entrenados sin ajuste fino de los pesos del host. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores lineales Plato's Key (`.loomkey/`) en Scaled FP16 que conectan las capas de tap de un modelo host con `loom-core-qwen4-lite` (Cut L04, L01 PLE a cero) |
| Parametros totales | No disponible (el repositorio contiene adaptadores, no un modelo completo; tamaños por adaptador: 96 MB, 54 MB y 96 MB) |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Scaled FP16 (formato de los adaptadores); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (los adaptadores se ajustan con aproximadamente 13K tokens de calibración en inglés neutro) |
| Licencia | apache-2.0 |
| Formato de pesos | `.loomkey/` (Scaled FP16), librería `mlx` |

## Arquitectura y entrenamiento

Los adaptadores son transformaciones lineales (Plato's Key) que se aplican sobre las activaciones extraídas de capas concretas (tap layers) de un modelo host. Para OLMo-2-0425-1B se usan las capas `[0, 4, 9, 13]`, para Gemma-3-1B-PT las capas `[0, 7, 15, 22]` y para SmolLM3-3B-Base las capas `[0, 10, 20, 30]`. El destino es el modelo núcleo `RogueWeights/loom-core-qwen4-lite` en su variante `Cut L04` con `L01 PLE` desactivado. El mecanismo permite, según el autor, conectar familias de modelos con tokenizadores incompatibles (BPE de 100K, SentencePiece de 262K y BPE tipo Llama-3 de 128K) sin compartir vocabulario.

El ajuste se realiza íntegramente en CPU mediante regresión ridge sobre aproximadamente 13K tokens de calibración en inglés neutro, sin palabras del dominio objetivo y sin ajuste fino de los pesos del modelo host. No se documenta el uso de RLHF, DPO ni datos de entrenamiento a gran escala; el proceso descripto es un calibrado estadístico de proyecciones lineales, no un entrenamiento de modelo de lenguaje.

## Capacidades

- Proyección de activaciones entre modelos host de familias distintas (OLMo-2, Gemma-3, SmolLM3) y `loom-core-qwen4-lite`.
- Soporte de tokenizadores incompatibles (BPE de 100K, SentencePiece de 262K, BPE tipo Llama-3 de 128K) sin compartir vocabulario entre host y núcleo.
- Inserción en múltiples capas (4 tap layers por host) para capturar representaciones en distintas profundidades.
- Compatibilidad con el ecosistema `mlx` (Apple Silicon) y con la librería `rogueweights-loom`.
- Flujo de trabajo con línea de comandos (`loom pull`, `loom console`) para cargar bundles de adaptadores.
- Capacidad de generación de texto, razonamiento, código o visión: no disponible (el repositorio no incluye un modelo generativo propio; hereda lo que ofrezca el modelo host y el núcleo).

## Casos de uso

- Evaluación de arquitecturas modulares: experimentar con la conexión de diferentes modelos host (OLMo-2-1B, Gemma-3-1B-PT, SmolLM3-3B) a un mismo modelo núcleo para comparar cómo influye la familia del host en la salida.
- Investigación sobre interoperabilidad de tokenizadores: probar qué calidad se obtiene al proyectar representaciones entre vocabularios BPE y SentencePiece sin reentrenar los modelos.
- Experimentación en Apple Silicon: aprovechar la librería mlx para ejecutar el pipeline en equipos con silicio de Apple sin GPUs dedicadas.
- Prototipado de aplicaciones de bajo coste: reutilizar un modelo host de 1B-3B y adaptadores de 54-96 MB para casos en los que no se puede desplegar un núcleo grande, siempre que se acepten las limitaciones de un modelo de nicho.
- Estudio académico de adaptadores lineales (ridge regression) como alternativa a LoRA o fine-tuning para transferencia entre familias.
- Integración en pipelines de evaluación de bundles (`loom pull --host ... --bundle starter`) para pruebas reproducibles de configuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Adaptadores: 54-96 MB por adaptador en Scaled FP16; el repositorio completo ocupa 0,3 GB.
- Modelo host: OLMo-2-0425-1B y Gemma-3-1B-PT (~1B parámetros) y SmolLM3-3B-Base (~3B parámetros); el modelo núcleo `loom-core-qwen4-lite` tendría que cargarse adicionalmente, sin que se documente su tamaño.
- VRAM estimada: no disponible de forma explícita; para los modelos host de 1B y 3B en FP16 se puede esperar un rango de 2-4 GB y 6-8 GB respectivamente, aunque el autor no lo especifica.
- GPU recomendadas: no disponible. Por la librería declarada (`mlx`), el despliegue apunta a Apple Silicon (M-series); no se documentan GPUs NVIDIA.
- Cabida en GPU de consumo: no documentado; los adaptadores individuales (54-96 MB) caben en cualquier GPU, pero el conjunto host + núcleo depende de sus tamaños.
- Opciones de despliegue: `mlx` con la librería `rogueweights-loom` (instalación vía `pip install "rogueweights-loom[mlx] @ git+https://github.com/rogueweights/loom.git"`); vLLM, llama.cpp, Ollama o TGI no constan como soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El repositorio no corresponde a una categoría estándar (no es un LLM completo ni un adapter LoRA convencional), y no se han publicado métricas que permitan compararlo con alternativas como LoRA, PEFT o adaptadores cross-family de otros autores.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RogueWeights/loom-keys-qwen4 | Adaptadores de 54-96 MB (host de 1B-3B) | no disponible | apache-2.0 | Hugging Face (mlx) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio contiene adaptadores, no un modelo de lenguaje completo: requiere cargar el modelo host correspondiente y `RogueWeights/loom-core-qwen4-lite` para funcionar.
- El ajuste se hizo con aproximadamente 13K tokens de calibración en inglés neutro sin palabras del dominio objetivo; no se documenta cobertura multilingüe ni evaluación en tareas fuera de ese dominio.
- No se han publicado benchmarks, métricas de perplejidad ni evaluaciones de calidad; el rendimiento real es desconocido.
- Repositorio sin uso ni popularidad (0 descargas, 0 likes) y creado el 26 de diciembre de 2026; se trata de un artefacto de reciente publicación sin validación comunitaria.
- La librería es `mlx`, orientada a Apple Silicon; el soporte en entornos CUDA/ROCm no está documentado.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- Licencia apache-2.0 en el repositorio de adaptadores; las licencias de los modelos host (OLMo-2, Gemma-3, SmolLM3) y del núcleo deben verificarse por separado, ya que Gemma-3 suele tener condiciones específicas de uso.
- No se recomienda su uso en producción sin una evaluación propia del pipeline completo y sin verificar el estado experimental del proyecto `rogueweights-loom`.

## Enlaces

- Página en Hugging Face: https://huggingface.co/RogueWeights/loom-keys-qwen4
- Modelo núcleo referenciado: https://huggingface.co/RogueWeights/loom-core-qwen4-lite
- Repositorio de la librería: https://github.com/rogueweights/loom
