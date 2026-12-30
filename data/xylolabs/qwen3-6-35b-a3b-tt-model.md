# Xylolabs/Qwen3.6-35B-A3B-tt-model

## Resumen
Xylolabs/Qwen3.6-35B-A3B-tt-model es un bundle de despliegue listo para ejecutar el modelo Qwen/Qwen3.6-35B-A3B (arquitectura Mixture-of-Experts con 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos) sobre hardware Tenstorrent Blackhole, concretamente sobre una o varias chips P150 (32 GB de GDDR6). No contiene pesos nuevos ni un fine-tune: reempaqueta los pesos originales en formato bfp4-packed y los sirve a través de un servidor HTTP compatible con OpenAI, basado en tensix-runner, tensix-kernels y ttnn 0.83.0.

La relevancia del paquete es que convierte un modelo MoE de 35B que normalmente requiere GPUs de 80 GB en un despliegue viable en un acelerador de 32 GB mediante cuantización de bloques flotantes de 4 bits (bfp4) cuantizada con el pipeline tensix-bfp-gptq de Xylolabs. El bundle está soportado por tt-model-manager de Tenstorrent y un aviso de sistema, y expone tanto el modo de generación estándar como el modo de razonamiento activado mediante la etiqueta think en el chat template.

El proyecto es comunitario e independiente de Tenstorrent Inc., se publica bajo Apache-2.0 y se ha actualizado el 29 de diciembre de 2026; todavía no registra descargas ni likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen3.6), empaquetado bfp4-packed para Tenstorrent Blackhole |
| Parametros totales | 35B (nombre del modelo: 35B-A3B) |
| Parametros activos | A3B (aproximadamente 3 000 millones, según nomenclatura upstream) |
| Longitud de contexto | 4 224 tokens por defecto en el servidor proporcionado |
| Tipos de cuantizacion | bfp4-packed (cuantización de bloques flotantes de 4 bits, vía tensix-bfp-gptq) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 (scripts, servidor y pesos upstream) |
| Formato de pesos | bfp4-packed (directorio bfp4-packed/, 23,59 GB), de Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix, commit d4b3949c68e0 |

Otros datos relevantes: pipeline text-generation; runtime ttnn 0.83.0; binarios tensix-runner y tensix-kernels con commits fijados en install.sh; SFPI 7.96.0 provisionado por el script de instalación.

## Arquitectura y entrenamiento
El modelo subyacente Qwen/Qwen3.6-35B-A3B es un transformer MoE de Qwen3.6 con 35B parámetros totales y unos 3B activos por token. Xylolabs no entrena ni hace fine-tune del modelo: finetune: Qwen/Qwen3.6-35B-A3B apunta al modelo base upstream y el bundle solo aporta la cuantización bfp4-packed y los kernels compilados para el chip Blackhole. La cuantización recurre a tensix-bfp-gptq, un pipeline GPTQ con bloques flotantes específico para la unidad Tensix.

El paquete se sirve mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0, mediante un servidor HTTP con API compatible con OpenAI. La única "innovación" técnica documentada por el paquete es el empaquetado de pesos bfp4 y la caché local de las expertas MoE que se "empaqueta" en el primer arranque, junto con la compilación de kernels TT-NN por longitud de prompt. No se documentan mejoras de atención, decodificación especulativa ni cambios en el procedimiento de entrenamiento. El caso de uso "thinking" se controla mediante la etiqueta think activada con chat_template_kwargs: enable_thinking = true.

## Capacidades
- Generación de texto a partir de texto (el paquete solo expone el modelo de Lenguaje: entrada de texto, salida de texto).
- Modo de razonamiento ("thinking") opcional: desactivado por defecto; se activa enviando enable_thinking: true en chat_template_kwargs.
- Soporte de tool calling: el comando tt-model check --tools valida el uso de herramientas; el changelog del 30 de diciembre de 2026 corrige que las llamadas a herramientas conserven los tipos de argumento.
- Streaming con listas y ocultación de cadenas de parada en el servidor (corrección del 30 de diciembre de 2026).
- Compatibilidad con clientes OpenAI a través de la API HTTP servida por tt-model serve.
- Capacidades multilingües: no disponibles en la información proporcionada; dependen del modelo base Qwen3.6-35B-A3B, no documentado aquí.

## Casos de uso
- Inferencia local sobre acelerador Tenstorrent: ejecutar un MoE de 35B en una sola chip P150 de 32 GB sin GPUs NVIDIA, mediante bfp4-packed. Es el caso principal del bundle y está validado con números de rendimiento recogidos en la sección de hardware.
- Prototipado de asistentes conversacionales en entornos controlados: 4 224 tokens de contexto y un único usuario (max_num_seqs: 1) encajan en pruebas internas, con la ventaja de un stack open source y licencia Apache-2.0.
- Evaluación de la cuantización bfp4 para investigación en formatos de bajo bit: comparar la pérdida de calidad frente al modelo Qwen3.6-35B-A3B en FP16/BF16 usando el mismo pipeline de inferencia.
- Validación de tool calling en pipelines de agentes: el soporte de enable_thinking y el parámetro --tools permiten probar cadenas de llamada a funciones en modo razonamiento, útil para prototipos de asistentes que deciden llamar a APIs.
- Inferencia en entornos de borde o "edge" con límite de potencia: con un TDP de 180 W y ~80 tokens/s de generación en P150, resulta adecuado para prototipos de razonamiento offline donde no interesa una GPU dedicada.
- Escalado a un QuietBox 2 con 4 chips Blackhole (perfil p300x2): máximos de ~105 tokens/s y 2 906 tokens/s de prompt-processing, útil para experimentos de inferencia paralela aún con un solo usuario por petición.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se incluyen mediciones de rendimiento operativo del servidor:

| Perfil | ISL | OSL | Usuarios | TTFT | Prompt-processing (tok/s) | Generación (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 261,5 | 1 958,0 | 80,31 | 54,8 | 0,606 | 1 chip bfp4-packed (d4096: 81,43) |
| p300 | 512 | 128 | 1 | 203,1 | 2 521,3 | 97,85 | 103,1 | 0,952 | 2 chips bfp4-packed (d4096: 95,80) |
| p300x2 | 512 | 128 | 1 | 176,2 | 2 906,2 | 104,99 | 183,9 | 1,573 | 4 chips bfp4-packed (d4096: 101,87) |

Mediciones realizadas en Blackhole p300c (TT-QuietBox 2, TDP 180 W, batch 1, decodificación sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz).

## Requisitos de hardware
- Hardware obligatorio: una chip Tenstorrent Blackhole (P150, 32 GB de GDDR6) para el perfil mínimo; versiones multi-chip p300 (2 chips) y p300x2 (4 chips Blackhole / TT-QuietBox 2) documentadas en los benchmarks.
- Sistema operativo y software: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0 y tenstorrent/tt-model-manager; el script install.sh provisiona SFPI 7.96.0 en el entorno virtual del bundle.
- Tamaño de pesos: 23,59 GB en bfp4-packed, más las cachés locales de expertos MoE que se generan en el primer arranque. El primer inicio también compila kernels TT-NN por longitud de prompt, lo que aumenta el tiempo de arranque.
- No se trata de un modelo que quepa en GPU de consumo NVIDIA: el formato bfp4-packed está pensado para la unidad Tensix del chip Blackhole, y el bundle no documenta una variante para RTX 4090/A100/H100.
- Modos de despliegue: tt-model pull / tt-model serve (puerto 20000) con API compatible con OpenAI; checkers tt-model check y tt-model check --tools; el proyecto no documenta despliegue con vLLM (aunque la etiqueta vllm aparece en las tags de Hugging Face), llama.cpp, Ollama ni TGI.
- Contexto y concurrencia: 4 224 tokens de contexto por defecto y max_num_seqs: 1; no se documentan configuraciones multi-usuario.
- Rendimiento esperado por chip (batch 1, ISL 512, OSL 128): 80,31 tok/s de generación y 261,5 ms de TTFT en P150; 97,85 tok/s en P300; 104,99 tok/s en P300x2.

## Comparativa con modelos similares

| Aspecto | Qwen3.6-35B-A3B-tt-model | Qwen3.6-35B-A3B (upstream) | Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix |
|---|---|---|---|
| Parámetros totales / activos | 35B / ~3B | 35B / ~3B | 35B / ~3B |
| Cuantización | bfp4-packed (GPTQ) | BF16/FP16 (según release upstream) | bfp4-packed (pesos brutos) |
| Contexto | 4 224 tokens en el servidor | Según ficha upstream (no disponible) | No aplica (solo pesos) |
| Plataforma | Blackhole P150/P300/P300x2 | GPUs NVIDIA/AMD u otros backends | Blackhole (formato Tensix) |
| Licencia | Apache-2.0 | Apache-2.0 (según este bundle) | Apache-2.0 |
| Propósito | Bundle de despliegue + servidor + kernels | Modelo de razonamiento general | Almacén de pesos bfp4 |

No se dispone de comparativas cuantitativas con modelos de tamaño equivalente (por ejemplo, otros MoE de ~35B) en la información proporcionada.

## Limitaciones y advertencias
- El contexto práctico del servidor es de solo 4 224 tokens y la concurrencia está fijada a 1 (max_num_seqs: 1): no es apto para cargas multi-usuario o documentos largos.
- Solo procesa texto (text in, text out); no hay visión, audio ni otros modales documentados.
- Idiomas soportados no especificados: cualquier uso multilingüe debe validarse contra el modelo base Qwen3.6-35B-A3B.
- Riesgo de alucinación inherente a un modelo de lenguaje de 35B cuantizado a 4 bits: la cuantización bfp4 sin datos de evaluación de precisión en la ficha implica que la degradación frente al modelo original no está cuantificada.
- Dependencias frágiles: commits fijados de tensix-runner y tensix-kernels, ttnn 0.83.0, TT-KMD >= 2.11 y SFPI 7.96.0; el propio changelog del 30 de diciembre de 2026 indica que es necesario volver a descargar el bundle tras correcciones.
- Primer arranque lento: empaquetado de cachés MoE y compilación de kernels por longitud de prompt.
- El proyecto es comunitario e independiente: Tenstorrent Inc. no lo respalda ni lo patrocina, y las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache-2.0 sin restricciones documentadas para uso comercial, siempre que se respeten los avisos de copyright (Jiyong Youn y Xylolabs Inc.) y la licencia upstream de los pesos.
- El paquete no ha recibido descargas ni likes en Hugging Face en el momento de su publicación: no existe evidencia pública de estabilidad en producción.

## Enlaces
- Hugging Face (bundle): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Pesos bfp4-packed: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-tt-model/
- tenstorrent/tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
