# sliderforthewin/Mistral-5-Nano-95B-A7B-XRay-Sushi-LoRA

## Resumen
Mistral-5-Nano-95B-A7B-XRay-Sushi-LoRA es un adaptador LoRA de bajo rango creado por el usuario sliderforthewin, diseñado específicamente como runtime adapter para el modelo base `beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi`, un modelo de tipo Mixture of Experts (MoE) de 95.000 millones de parámetros totales y 7.000 millones activos, según indica su nomenclatura. El adaptador se empaqueta en formato `layerstream-sushi-wide1` y está pensado para ser cargado dinámicamente por el runtime Sushi mediante la bandera `--lora`, lo que permite aplicar la especialización sin modificar los pesos base.

El propósito declarado del autor no es la publicación de un modelo de propósito general, sino servir como banco de pruebas para la implementación de inferencia LoRA en el runtime Sushi (referencia al PR `beamivalice/sushi#1639`), en un entorno orientado a Apple Silicon y Metal. Se trata, por tanto, de un artefacto técnico de interés para desarrolladores que trabajan en inferencia personalizada sobre modelos MoE y para validar cuentas exactas de memoria residente con cuantización y adaptadores.

Por su naturaleza (adaptador de investigación, con cero descargas y cero valoraciones en el momento de redactar esta ficha, y sin licencia declarada), no debe considerarse un modelo listo para producción sin verificar la licencia del modelo base y la estabilidad del runtime experimental.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo base MoE; rango=16, alpha=32.0, escala=2.0 |
| Parámetros totales | 95B (modelo base; el adaptador ocupa ~60,02 MiB) |
| Parámetros activos | 7B (según nomenclatura A7B del modelo base; MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el adaptador se almacena en FP32 / `float32`) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | `layerstream-sushi-wide1` (`adapter.safetensors` + `adapter_config.json`) |

Otros datos técnicos del adaptador:
- Capas adaptadas: 19 capas (38, 39, 41, 43, 45, 47, 48, 50, 52, 54, 56, 57, 59, 61, 63, 64, 66, 68, 69).
- Capa límite: 37.
- Objetivos adaptados (13): `attention.wq`, `attention.wk`, `attention.wv`, `attention.wo`, `attention.wo_gate`, `attention.w_beta`, `attention.w_decay`, `ffn.ffn.w1`, `ffn.ffn.w2`, `routed_expert_up_proj`, `routed_expert_down_proj`, `shared_experts.w1`, `shared_experts.w2`.
- Escalado WiSE-FT: 0.50 (con `sqrt(0.50)` aplicado a `lora_a` y `lora_b`), configuración "Clean-Stock".
- Tamaño de archivo: 62.937.168 bytes (~60,02 MiB).
- SHA-256 del adaptador: `c60ef7b39a5f9920ccfac0d0e45ef4a0fb317183d37d7978a65e1175320ee1e5`.
- Tamaño total del repositorio: 0,1 GB.

## Arquitectura y entrenamiento
El adaptador aplica una LoRA de rango 16 con alpha 32 (escala 2.0) sobre las capas de atención y de FFN/MoE del modelo base `beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi`. Los nombres de los objetivos (`routed_expert_up_proj`, `routed_expert_down_proj`, `shared_experts.w1/w2`, `attention.w_beta`, `attention.w_decay`) indican que el modelo base combina mecanismos de atención con componentes tipo Mixture of Experts y atención con parámetros de decay/beta, aunque la arquitectura exacta del modelo base no está detallada en la información disponible.

El adaptador se ha generado con `lora_round="trainer"` y pesos en `float32`, aplicando un escalado WiSE-FT de 0,50 (factor `sqrt(0.50)` sobre `lora_a` y `lora_b`), lo que típicamente se usa para interpolar evaluación y entrenamiento y reducir pérdida de capacidad general. No se especifican los datos de entrenamiento, el número de tokens, ni si se empleó RLHF/DPO. Como señal de validación, el autor reporta una NLL de validación que pasa de 0,658717 a 0,586401 (-10,98 %, mejora en 5/5 elementos de validación).

## Capacidades
- Adaptación específica de bajo rango sobre un modelo base MoE de 95B/7B activos, orientada a inferencia en runtime Sushi.
- Soporte de carga dinámica como adaptador `--lora` en tiempo de ejecución.
- Diseñado para entornos Apple Silicon / Metal (etiquetas `apple-silicon`, `metal`).
- Capacidades de generación de texto, razonamiento, código o matemáticas: no disponibles de forma verificable (dependen del modelo base, cuyas capacidades no se detallan).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; los nombres `attention.w_beta` y `attention.w_decay` sugieren mecanismos de atención con decaimiento, pero no se especifican capacidades asociadas.

## Casos de uso
- Validación de inferencia LoRA en runtime Sushi: cargar el adaptador con `sushi --serve --model  --lora ./mistral5-xray-lora` para comprobar que la implementación del PR #1639 funciona con pesos FP32 y capas adaptadas concretas.
- Auditoría de memoria residente: ejecutar `sushi memory-bill ... --json` para verificar que `weights_extra_bytes` coincide con 148.267.008 bytes y que no hay `refusal_reason`, útil en pipelines de CI para detectar regresiones de memoria en el runtime.
- Pruebas de portabilidad Apple Silicon: dado el enfoque Metal/Apple Silicon, sirve para medir latencia y consumo de memoria en chips Apple con un modelo MoE y un adaptador acoplado.
- Investigación en adaptadores WiSE-FT: permite estudiar el efecto del escalado 0,50 con `sqrt(0.50)` en `lora_a`/`lora_b` sobre la pérdida de generalidad en un modelo base MoE.
- Referencia de formato `layerstream-sushi-wide1`: útil como ejemplo reproducible de empaquetado de adaptador (configuración de rango, alpha, capas, objetivo, SHA-256) para otros desarrolladores.
- Benchmark de serving con adaptadores dinámicos: comparar throughput entre servido con y sin `--lora` para evaluar el sobrecoste de aplicar adaptadores en caliente.
- Reproducción de la validación NLL: si se dispone del conjunto de validación, se puede comprobar la reducción reportada del 10,98 % en la pérdida.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la NLL de validación:

| Métrica | Antes | Después | Variación |
|---|---|---|---|
| NLL de validación (5 elementos) | 0,658717 | 0,586401 | -10,98 % (mejora 5/5) |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma exacta; el modelo base ha de cargar en memoria (95B parámetros totales, 7B activos). El adaptador consume exactamente 148.267.008 bytes adicionales según `memory-bill` del autor (66B? no, ~148 MB residentes).
- GPU recomendadas: no disponible. El autor indica orientación a Apple Silicon / Metal.
- Cabida en GPU de consumo: no disponible; con 95B parámetros totales y pesos en FP16/BF16 no cabría en GPU consumer de 24 GB sin cuantización agresiva, pero no hay datos de cuantizaciones soportadas.
- Opciones de despliegue: runtime Sushi (con `--serve` y `--lora`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible. No se proporcionan datos de rendimiento ni detalles de modelos comparables; la única referencia es el modelo base `beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi`, sobre el que este adaptador se aplica. Las comparaciones con otros adaptadores LoRA o modelos MoE de ~95B/~7B activos no están documentadas en la información disponible.

## Limitaciones y advertencias
- Licencia no declarada: no se especifica licencia del adaptador; debe verificarse la licencia del modelo base antes de cualquier uso comercial.
- Uso experimental: el autor lo publica como artefacto de prueba para un PR concreto (`beamivalice/sushi#1639`), sin garantías de estabilidad.
- Cero descargas y cero valoraciones: no hay evidencia comunitaria de uso o validación.
- Riesgo de alucinación: no evaluado; depende del modelo base.
- Idiomas y contexto: no disponibles; no se puede asumir soporte multilingüe ni ventana de contexto.
- Dependencia estricta del runtime Sushi y del formato `layerstream-sushi-wide1`: no es portable a vLLM, llama.cpp u otros runtimes sin conversión.
- Almacenado en FP32: consume más memoria que un adaptador cuantizado y exige soporte del runtime.
- La mejora reportada (NLL -10,98 %) se mide sobre 5 elementos de validación, muestra insuficiente para conclusiones generales.
- No se documenta el conjunto de datos de entrenamiento del adaptador, lo que impide auditar sesgos o contaminación.

## Enlaces
- Hugging Face: https://huggingface.co/sliderforthewin/Mistral-5-Nano-95B-A7B-XRay-Sushi-LoRA
- Modelo base: https://huggingface.co/beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi
- Pull request del runtime Sushi: https://github.com/beamivalice/sushi/pull/1639
