# Xylolabs/GLM-5.3-Flash-Strata-tt-model

## Resumen

GLM-5.3-Flash-Strata-tt-model es un paquete de despliegue (no un modelo entrenado desde cero) publicado por Xylolabs que permite ejecutar el modelo zai-org/GLM-5.3-Flash sobre hardware Tenstorrent Blackhole, concretamente en una TT-QuietBox 2 con cuatro chips P300c conectados en anillo 1x4. El repositorio no almacena pesos: carga directamente los de zai-org/GLM-5.3-Flash y construye un almacén de pesos local en formato EP4 para el backend Strata.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) de la familia GLM, orientado a generación de texto. El paquete integra tt-strata, tensix-runner y tensix-kernels sobre ttnn 0.83.0, y expone un servidor HTTP compatible con la API de OpenAI para su uso desde clientes estándar.

Su relevancia es acotada pero específica: demuestra la viabilidad de servir un MoE de gran tamaño en aceleradores Tenstorrent con paralelismo tensor (TP4) y de expertos (EP4) a través de cuatro chips, un nicho que hasta ahora dependía casi por completo de GPUs NVIDIA. La licencia del bundle es Apache-2.0 y los pesos conservan la licencia MIT del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base GLM-5.3-Flash); paquete de despliegue con paralelismo TP4+EP4 sobre Tenstorrent Blackhole |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE; no se especifica el ratio de activación) |
| Longitud de contexto | 4.224 tokens por defecto |
| Tipos de cuantizacion | no disponible (el almacén de pesos EP4 Strata ocupa ~295 GB en NVMe; el formato de precisión no se detalla) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); Apache-2.0 (scripts del bundle y código de servidor) |
| Formato de pesos | Pesos cargados directamente desde zai-org/GLM-5.3-Flash; almacén local EP4 Strata construido en el primer arranque |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer con mezcla de expertos según las etiquetas del repositorio, pero la model card no aporta detalles sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO. Toda esa información debe consultarse en la model card del modelo base.

La innovación de este paquete es de infraestructura, no de modelado: implementa paralelismo tensor en 4 vías (TP4) combinado con paralelismo de expertos en 4 vías (EP4) sobre cuatro chips Blackhole p300c, con un anillo FABRIC_1D_RING. La decodificación usa trazado plano (plain traced decode) con MTP desactivado. El almacén de pesos EP4 se genera localmente a partir de los pesos originales y ocupa aproximadamente 295 GB en NVMe; la carga en frío de los pesos en la GDDR6 de los cuatro chips tarda unos 109 segundos una vez empaquetado el almacén. La paridad capa por capa frente a FP32 en CPU se valida, pero no se han ejecutado suites completas de tareas downstream.

## Capacidades

- Generación de texto en modo servidor con API compatible con OpenAI.
- Ejecución de un modelo MoE de gran tamaño sobre aceleradores Tenstorrent Blackhole.
- Paralelismo tensor y de expertos en cuatro chips con comunicación por anillo.
- Servicio de un único usuario simultáneo (`max_num_seqs: 1`).
- Contexto de 4.224 tokens por defecto.
- No se documentan capacidades de tool calling, agentes, visión ni audio.
- No se documentan capacidades multilingües específicas.

## Casos de uso

- Evaluación de hardware Tenstorrent: permite a un equipo medir el rendimiento real de un MoE GLM sobre cuatro Blackhole p300c con TTFT, prefill y decode medidos, útil para decidir si la plataforma encaja en un despliegue concreto.
- Prototipado de inferencia en entornos sin GPU NVIDIA: sirve para validar pipelines de generación de texto sobre aceleradores alternativos con una API compatible con OpenAI.
- Investigación en paralelismo de expertos: el paquete documenta la configuración TP4+EP4 y el almacén EP4, lo que lo convierte en una referencia práctica para estudiar el reparto de expertos entre chips.
- Pruebas de integración de servidores compatibles con OpenAI: al exponer un endpoint HTTP estándar, se puede conectar a clientes y frameworks existentes para pruebas de humo y validación de contratos de API.
- Benchmarking energético: la model card reporta potencia (196,4 W) y energía por token (7,224 J/tok) medidas con hwmon a 4 Hz, lo que permite comparar eficiencia frente a otras plataformas.
- Validación de paridad numérica: la comprobación capa por capa frente a FP32 en CPU sirve como caso de prueba para verificar la corrección de kernels personalizados en ttnn.
- Demostración interna de serving MoE en hardware no convencional para equipos que ya operan TT-QuietBox 2.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card, medidos en TT-QuietBox 2 (4 x Blackhole p300c, anillo 1x4, 125 W TDP por chip), batch 1, decodificación trazada sin MTP, ttnn 0.83.0:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Decode (tok/s/usuario) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p300x2 | 512 | 128 | 1 | 2.325,0 | 220,23 | 27,18 | 196,4 | 7,224 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: TT-QuietBox 2 o 2 x p300c, es decir, cuatro chips Tenstorrent Blackhole p300c en anillo 1x4, con 128 GB totales de GDDR6.
- Sistema operativo: Linux x86_64.
- Requisitos de software: TT-KMD >= 2.11, ttnn 0.83.0, tt-model-manager y SFPI 7.96.0 (el instalador lo añade al venv si la toolchain del host difiere).
- Almacenamiento: aproximadamente 295 GB en NVMe para el almacén de pesos EP4 Strata, generado en el primer arranque.
- VRAM: no aplica en el sentido convencional; el modelo se reparte entre la GDDR6 de los cuatro chips (28,19 GiB por chip en la medición reportada).
- No cabe en GPU de consumo: requiere hardware Tenstorrent dedicado.
- Despliegue: mediante `tt-model pull`, `tt-model serve`, `tt-model check` y `tt-model stop`; servidor HTTP compatible con OpenAI en el puerto indicado.
- Latencia y throughput medidos: TTFT de 2.325 ms, prefill de 220,23 tok/s y decode de 27,18 tok/s por usuario con ISL 512 y OSL 128.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros paquetes de despliegue comparables ni métricas del modelo base frente a alternativas, por lo que no es posible establecer una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Plataforma |
|---|---|---|---|---|
| GLM-5.3-Flash-Strata-tt-model | no disponible | 4.224 tokens | MIT (pesos) / Apache-2.0 (bundle) | Tenstorrent Blackhole x4 |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere exactamente cuatro chips Blackhole en anillo 1x4; no es desplegable en otras configuraciones.
- El primer arranque construye un almacén de pesos de ~295 GB en NVMe, lo que exige espacio y tiempo considerables.
- Solo texto, un único usuario simultáneo (`max_num_seqs: 1`) y contexto por defecto de 4.224 tokens.
- Es un port comunitario experimental: la paridad capa por capa en CPU FP32 pasa, pero no se han ejecutado suites completas de tareas downstream.
- La carga en frío de pesos tarda unos 109 segundos.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe; deben evaluarse en el modelo base.
- La licencia MIT de los pesos permite uso comercial, pero el bundle incluye componentes con licencia Apache-2.0 y dependencias de terceros cuyos términos conviene revisar.
- El rendimiento medido corresponde a batch 1 y a una configuración de hardware concreta; no debe extrapolarse a otros escenarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/GLM-5.3-Flash-Strata-tt-model
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- tt-strata: https://github.com/XylolabsInc/tt-strata/tree/2caf4337c4d2f121c1d8e93a8ae31fbd074653e9
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/4643e3a330d8e5e4f9b9e2ecf6ba9015f36c9fa6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/d402c27338b8f267a45f9dcf790f3bef5800e62b
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
