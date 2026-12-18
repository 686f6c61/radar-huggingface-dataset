# ubm/Swift-Qwen4-35B-A3B-IQ3_XXS-Basalt-Ampere

## Resumen

Swift-Qwen4-35B-A3B-IQ3_XXS-Basalt-Ampere es un paquete precompilado en formato `.basalt` del modelo Swift-Qwen4-35B-A3B (variante afinada de Qwen4-35B-A3B por UkisAI) en cuantizacion GSQ-RCO IQ3_XXS, empaquetado por el usuario ubm especificamente para GPUs NVIDIA Ampere (`sm_86`, serie RTX 3000). Integra el backbone cuantizado, la tabla Engram, el drafter de decodificacion especulativa DFlash 2 y el codificador de vision BF16 en un unico artefacto listo para servir.

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite velocidades de decodificacion propias de un modelo mucho mas pequeno. La variante Swift reduce en un 54% los tokens de razonamiento (etiquetas think) manteniendo o mejorando la precision en codigo y tareas agenticas respecto al Qwen4 base.

Su relevancia practica radica en que demuestra que un MoE de 35B puede ejecutarse en GPUs consumer de 8 GB de VRAM (RTX 3070, RTX 3060 Ti) con 32 GB o mas de RAM de sistema, alcanzando mas de 100 tok/s de decodificacion media y 1.971 tok/s de prefill en una sesion sostenida de 2 horas con 132k de contexto. Es un caso de estudio de ingenieria de despliegue mas que un modelo nuevo: el interes esta en la combinacion de cuantizacion agresiva IQ3_XXS, offloading de expertos a RAM/PCIe y decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base Qwen4-35B-A3B; incluye codificador de vision BF16 y drafter DFlash 2 |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | ~3B (A3B, segun nomenclatura del modelo base) |
| Longitud de contexto | Hasta 131.072 tokens (configuracion recomendada `--max-context 131072`) |
| Tipos de cuantizacion | IQ3_XXS (GSQ-RCO), KV cache q4_0; vision en BF16 |
| Idiomas soportados | No disponible (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (paquete precompilado para el motor Basalt); el modelo upstream esta en GGUF |
| Tamano del repositorio | 30,2 GB |
| GPU objetivo | NVIDIA Ampere `sm_86` (RTX 3000 series) |
| VRAM recomendada | 8 GB (con 32 GB+ de RAM de sistema) |

## Arquitectura y entrenamiento

El backbone es un transformer Mixture-of-Experts derivado de Qwen4-35B-A3B: 35B de parametros totales con ~3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Sobre esa base, UkisAI aplico un afinado orientado a eficiencia de razonamiento (Swift) que, segun la model card, reduce un 54% los tokens de pensamiento (etiquetas think) con mejor precision en codigo y flujos agenticos. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El paquete anade tres componentes de inferencia: (1) una tabla Engram que se descarga a RAM de sistema mediante `--ple-io direct`; (2) un drafter DFlash 2 para decodificacion especulativa, que acelera la generacion verificando propuestas del modelo pequeno contra el backbone; y (3) un codificador de vision BF16 que puede ejecutarse en CPU (`--vision cpu`) para liberar VRAM. El motor Basalt gestiona una cache de expertos en VRAM con una tasa de acierto medida del 96,1% (87,2% en VRAM, 9,3% via PCIe, 3,5% en RAM), lo que explica que el modelo quepa en 8 GB de VRAM pese a sus 35B de parametros.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con un consumo de tokens de pensamiento reducido un 54% respecto al Qwen4 base.
- Generacion y comprension de codigo, con mejoras declaradas en precision de codigo y tareas agenticas.
- Razonamiento matematico (se mencionan benchmarks de matematicas en la sesion de medicion).
- Vision: codificador BF16 integrado para entradas de imagen, ejecutable en GPU o CPU.
- Flujos agenticos multi-paso (se cita OpenCode como caso de uso real medido).
- Decodificacion especulativa mediante drafter DFlash 2.
- Contexto largo de hasta 132k tokens con offloading de cache de conversacion a RAM (64k restaurados en ~71 ms).
- Capacidades multilingues: no disponibles (no declaradas).
- Tool calling / function calling: no disponible (no declarado explicitamente en la model card).

## Casos de uso

- Agentes de codigo en local: el modelo puede servir como backend de un agente tipo OpenCode con 132k de contexto, ejecutandose en una RTX 3070 de 8 GB y 32 GB de RAM, con decodificacion superior a 100 tok/s que mantiene la interactividad en bucles multi-paso.
- Asistencia de programacion en estaciones de trabajo con GPU consumer: gracias a la cuantizacion IQ3_XXS y al offloading de la tabla Engram, un equipo con RTX 3060 Ti puede ofrecer un MoE de 35B sin depender de la nube.
- Analisis de imagenes con contexto largo: el codificador de vision BF16 permite procesar capturas, diagramas o documentos escaneados junto a conversaciones extensas, ejecutando la torre de vision en CPU para no competir por VRAM.
- Razonamiento matematico y resolucion de problemas con presupuesto de tokens ajustado: la reduccion del 54% en tokens de pensamiento abarata cada consulta y reduce la latencia percibida frente al Qwen4 base.
- Despliegue en entornos con restricciones de conectividad o privacidad: al ser un paquete local Apache 2.0, encaja en escenarios donde los datos no pueden salir de la maquina (sanidad, legal, desarrollo interno).
- Servidor de inferencia multiusuario en un solo nodo: el motor Basalt expone un endpoint HTTP (`--port 8080`) con prefill de ~2.000 tok/s, adecuado para un equipo pequeno que comparte una GPU de 8 GB y RAM abundante.
- Prototipado de investigacion sobre MoE y decodificacion especulativa: la combinacion de DFlash 2, cache de expertos y offloading PCIe/RAM sirve como banco de pruebas reproducible de tecnicas de inferencia eficiente.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Si incluye mediciones de rendimiento de inferencia en una sesion sostenida de 2 horas (243 peticiones, mas de 14M de tokens de prompt) sobre RTX 3070 8 GB + 32 GB DDR4:

| Metrica | Valor |
|---|---|
| Velocidad media de decodificacion | 101,1 tok/s (pico 143,3 tok/s) |
| Velocidad media de prefill | 1.971 tok/s (pico 2.945 tok/s) |
| Tasa de acierto de cache de expertos | 96,1% (87,2% VRAM / 9,3% PCIe / 3,5% RAM) |
| Restauracion de cache de conversacion | ~71 ms para 64k de contexto |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 8 GB es el objetivo declarado; la configuracion recomendada reserva 384 MiB (`--vram-reserve-mib 384`) para escritorio/GUI/RDP.
- RAM de sistema: 32 GB o mas, necesarios para alojar la tabla Engram, la cache de expertos descargada y el offloading de conversaciones de 64k.
- GPU recomendadas: RTX 3070 8 GB (probado), RTX 3060 Ti 8 GB; cualquier GPU Ampere `sm_86`. No es compatible con arquitecturas anteriores a Ampere segun el empaquetado (`basalt-ampere`).
- Cabe en GPU consumer: si, en RTX 3070 / 3060 Ti de 8 GB con 32 GB de RAM.
- Opciones de despliegue: motor Basalt (`basalt serve`), con drafter DFlash 2, `--vision cpu`, `--kv q4_0`, `--ple-io direct` y `--max-context 131072`. El modelo upstream esta en GGUF (compatible con llama.cpp y derivados), pero este paquete `.basalt` requiere Basalt.
- Latencia y throughput: 101,1 tok/s de decodificacion media y 1.971 tok/s de prefill medio en la sesion medida; restauracion de 64k de contexto en ~71 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-IQ3_XXS-Basalt-Ampere (este) | 35B totales / ~3B activos | 131.072 | Apache 2.0 | `.basalt` (GGUF upstream) | Paquete para Ampere `sm_86`, vision BF16, DFlash 2 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | Apache 2.0 | safetensors / GGUF | Modelo original; sin la reduccion del 54% de tokens think |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | Apache 2.0 | safetensors | Afinado de eficiencia de razonamiento, sin empaquetado Basalt |
| ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | Misma cuantizacion GSQ-RCO en GGUF, sin drafter ni vision integrados |

No se dispone de datos de rendimiento de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La cuantizacion IQ3_XXS es muy agresiva (3 bits por peso aproximadamente); cabe esperar degradacion de calidad frente a BF16 o Q4, especialmente en tareas de razonamiento fino y codigo complejo.
- El rendimiento medido (101 tok/s) depende fuertemente de la tasa de acierto de la cache de expertos (96,1%); con menos RAM o PCIe mas lento la velocidad caera de forma notable.
- El paquete esta compilado para `sm_86` (Ampere); no funcionara en GPUs anteriores ni, sin recompilar, en Ada/Hopper.
- El modelo base Qwen4-35B-A3B no declara idiomas soportados en esta ficha; no hay garantia de calidad multilingue mas alla del ingles y chino habituales en la familia Qwen.
- No se declara soporte explicito de tool calling ni function calling; en flujos agenticos habra que validar el formato de llamadas a herramientas.
- Riesgo de alucinacion propio de un modelo de 3B activos y cuantizacion de 3 bits; conviene verificar salidas en dominios criticos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo upstream y los afinados de terceros pueden tener condiciones adicionales no reflejadas aqui.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un empaquetado reciente y poco validado por la comunidad.
- La ejecucion de la torre de vision en CPU anade latencia en entradas de imagen; en cargas con muchas imagenes puede ser un cuello de botella.

## Enlaces

- Hugging Face: https://huggingface.co/ubm/Swift-Qwen4-35B-A3B-IQ3_XXS-Basalt-Ampere
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Afinado Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF upstream: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Motor Basalt (upstream): https://github.com/jesdga95/basalt
- Fork Ampere: https://github.com/dunkman/basalt-ampere
- Fork Ampere alternativo: https://github.com/penchopenchov/basalt-ampere
