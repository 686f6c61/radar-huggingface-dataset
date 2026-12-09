# xuanzhu07/Sight-RLT

## Resumen

Sight-RLT es un conjunto de checkpoints de investigación para robótica basados en el artículo "Sight-RLT: Control-Oriented RL Tokens from Vision-Language-Action Models", publicado por el autor xuanzhu07 (usuario de GitHub theSleepyPig). No se trata de un modelo de lenguaje generalista, sino de un artefacto de aprendizaje por refuerzo orientado a tareas de manipulación robótica fina sobre el entorno ManiSkill-Fine, concretamente en las tareas Peg, Kit, Lift y Charger.

El paquete incluye bases ajustadas mediante SFT (supervised fine-tuning) derivadas de OpenPI π₀.₅, que a su vez incorpora PaliGemma/Gemma, junto con readouts específicos para la variante Sight-RLT, un autoencoder de reconstrucción RLT y políticas entrenadas con RL. El modelo resuelve el problema de convertir representaciones internas de un modelo visión-lenguaje-acción (VLA) en señales de control útiles para aprendizaje por refuerzo online, lo que permite especializar políticas robóticas más allá del comportamiento imitado.

La relevancia actual del proyecto radica en su enfoque híbrido: parte de un VLA preentrenado y aplica RL para refinar el control motor en tareas con contacto físico preciso. El repositorio ocupa 64,2 GB e incluye múltiples semillas y checkpoints por episodio, lo que lo convierte en un recurso pensado para reproducibilidad experimental más que para despliegue directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de OpenPI π₀.₅ con PaliGemma/Gemma; readouts RL específicos por tarea |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | gemma |
| Formato de pesos | safetensors (bases), .pt (readouts y checkpoints RL) |

## Arquitectura y entrenamiento

La arquitectura parte de OpenPI π₀.₅, un modelo visión-lenguaje-acción que combina un backbone tipo PaliGemma/Gemma con cabezas de acción para control robótico. Sobre esa base, el autor entrena bases específicas por tarea mediante SFT en ManiSkill-Fine (Peg, Kit, Lift, Charger), y posteriormente aplica un esquema de RL online que introduce dos variantes: Sight-RLT, que aprende un readout Action-Q sobre tokens orientados al control, y RLT, que emplea un autoencoder de reconstrucción. Además se incluyen los métodos PD (Policy Decorator) y PLD (residual specialist).

El entrenamiento se organiza por tareas y semillas (0 a 4), con checkpoints guardados en los episodios 00440, 00460, 00480 y 00500, lo que permite analizar la curva de aprendizaje y la estabilidad entre ejecuciones. Cada base incluye `model.safetensors`, `metadata.pt` y estadísticas de normalización por dataset (`norm_stats.json`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO en el sentido clásico de modelos de lenguaje.

## Capacidades

- Control robótico de manipulación fina en cuatro tareas de ManiSkill-Fine: Peg (inserción de clavija), Kit (ensamblaje de kit), Lift (levantamiento) y Charger (conexión de cargador).
- Percepción visual y razonamiento visuolingüístico heredados del backbone VLA (PaliGemma/Gemma).
- Aprendizaje por refuerzo online a partir de una base SFT, con readouts específicos para estimar valores de acción.
- Soporte de múltiples métodos de refinamiento: Sight-RLT, RLT, PD y PLD.
- Reproducibilidad mediante semillas y checkpoints intermedios por episodio.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en RL robótico: usar las bases SFT y los readouts para reproducir los experimentos del paper y comparar métodos (Sight-RLT frente a RLT, PD y PLD) en igualdad de condiciones.
- Benchmarking de algoritmos de RL: los checkpoints por episodio y semilla permiten medir estabilidad y convergencia entre ejecuciones en las cuatro tareas.
- Desarrollo de políticas de inserción precisa: la tarea Peg sirve como banco de pruebas para control con tolerancias milimétricas y contacto físico.
- Ensamblaje industrial simulado: la tarea Kit permite evaluar políticas en secuencias de manipulación multiobjeto dentro de ManiSkill.
- Manipulación de objetos y conexión de dispositivos: las tareas Lift y Charger cubren agarre y alineación fina, útiles para prototipos de robótica de servicio.
- Estudio de representaciones internas de VLA: el autoencoder RLT y el readout Action-Q permiten analizar qué información de los tokens del VLA es útil para el control.
- Reproducibilidad de publicaciones: el uso de revisiones por hash de commit y la estructura por semillas facilita replicar resultados en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio (64,2 GB) incluye múltiples checkpoints y no equivale a los requisitos de un único modelo cargado.
- GPU recomendadas: no disponible; por el origen (OpenPI π₀.₅ con backbone PaliGemma/Gemma) es previsible que requiera GPU con memoria suficiente para un VLA, pero no se confirma en la información.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el flujo previsto es mediante el repositorio de código del proyecto (scripts de entrenamiento y evaluación), no mediante servidores de inferencia de propósito general como vLLM u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tareas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sight-RLT | VLA + RL sobre OpenPI π₀.₅ | ManiSkill-Fine (Peg, Kit, Lift, Charger) | no disponible | gemma | Hugging Face (xuanzhu07/Sight-RLT) |
| OpenPI π₀.₅ | VLA base | Manipulación general | no disponible | según OpenPI | GitHub Physical-Intelligence/openpi |
| RLT (variante incluida) | VLA + RL con autoencoder | ManiSkill-Fine | no disponible | gemma | Incluida en este repositorio |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para despliegue en producción ni para uso general fuera de ManiSkill-Fine.
- Idiomas: solo inglés según la model card; no hay soporte multilingüe documentado.
- Sesgos: no documentados en la información disponible; al heredar PaliGemma/Gemma, puede arrastrar sesgos del backbone.
- Riesgo de alucinación: no evaluado en el contexto robótico; las políticas pueden fallar en escenarios fuera de distribución.
- Licencia: sujeta a los términos de Gemma y de OpenPI π₀.₅ (PaliGemma/Gemma); es necesario revisar LICENSE.md y NOTICE.txt antes de cualquier uso comercial.
- Restricciones de contexto y de tareas: las políticas están especializadas por tarea y semilla, por lo que no generalizan automáticamente a otras tareas de manipulación.
- Requisitos de reproducción: es necesario fijar revisiones por hash de commit para garantizar la reproducibilidad de los experimentos.
- Tamaño del repositorio: 64,2 GB, lo que implica descargas selectivas mediante patrones permitidos.

## Enlaces

- Hugging Face: https://huggingface.co/xuanzhu07/Sight-RLT
- Repositorio de código: https://github.com/theSleepyPig/Sight-RLT
- Paper: https://arxiv.org/abs/2612.07033
- Página del proyecto y demos: https://thesleepypig.github.io/Sight-RLT-web/
- OpenPI π₀.₅: https://github.com/Physical-Intelligence/openpi
