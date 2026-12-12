# oteam/proteinmpnn-noise020

## Resumen

ProteinMPNN es un modelo de diseño inverso de proteínas (inverse folding) que, dada una estructura tridimensional de esqueleto proteico fija, genera secuencias de aminoácidos compatibles con esa geometría. La implementación original procede del laboratorio de David Baker (Dauparas et al., *Science*, 2022) y este repositorio concreto, `oteam/proteinmpnn-noise020`, es una reimplementación no oficial publicada por el equipo OFoldX dentro de su librería `ofoldx`.

Esta variante concreta es el modelo de esqueleto completo (átomos N, CA, C y O) entrenado con ruido de coordenadas de 0,20 Å, una de las cinco variantes de ruido de la familia ProteinMPNN de OFoldX. El ruido de coordenadas en entrenamiento actúa como regularización frente a estructuras imperfectas, algo habitual en modelos predictivos como AlphaFold, por lo que esta variante resulta especialmente útil cuando el esqueleto de entrada no es experimental sino predicho.

El modelo es muy compacto (1.673.592 parámetros, en torno a 1,67 M) y está orientado a tareas de biología computacional y diseño de proteínas, no a generación de texto. Su relevancia radica en que permite rediseñar secuencias sobre esqueletos existentes con restricciones posicionales, perfiles de secuencia y posiciones fijas, integrándose en flujos de diseño computacional de proteínas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (message-passing) autorregresiva sobre grafo espacial de residuos k-NN; 3 bloques de encoder y 3 de decoder, tamaño oculto 128, 48 vecinos |
| Parametros totales | 1.673.592 (aprox. 1,67 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el grafo se construye por vecinos espaciales, no por ventana de tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ProteinMPNN representa cada residuo como un nodo de un grafo de vecinos espaciales más cercanos (48 vecinos) y codifica la geometría del esqueleto mediante bloques de paso de mensajes. El decoder genera los residuos de forma autorregresiva siguiendo un orden causal muestreado, lo que permite condicionar cada posición en las ya decodificadas. Esta variante emplea los cuatro átomos de esqueleto (N, CA, C, O) y añade ruido gaussiano de 0,20 Å a las coordenadas durante el entrenamiento, lo que la hace más robusta ante esqueletos con imprecisión estructural.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables en este dominio). La información disponible indica únicamente la variante de ruido y la configuración de bloques y vecinos. La implementación depende de la librería `ofoldx` y se distribuye como pesos safetensors.

## Capacidades

- Diseño de secuencia sobre esqueleto fijo (inverse folding) para proteínas con átomos N, CA, C y O.
- Generación autorregresiva con orden de decodificación muestreado.
- Soporte de posiciones fijas durante el diseño.
- Soporte de identidades ligadas (tied identities) entre posiciones.
- Restricciones de aminoácidos específicas por posición.
- Uso de perfiles de secuencia como condicionamiento.
- Puntuación de secuencias: cálculo de log-verosimilitud negativa (NLL) global y por residuo en nats por residuo, con múltiples órdenes de decodificación.
- Integración con un empaquetador de cadenas laterales (MPNN Packer) para generar coordenadas de side-chain tras el diseño.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües.

## Casos de uso

- Rediseño de secuencias sobre estructuras predichas: al haberse entrenado con ruido de 0,20 Å, esta variante es adecuada para esqueletos generados por predictores como AlphaFold, donde la geometría no es exacta; el pipeline `design` de `ofoldx` acepta la estructura en CIF y devuelve candidatos con sus puntuaciones.
- Puntuación de compatibilidad secuencia-estructura: el pipeline `score` calcula la NLL por residuo con varios órdenes de decodificación (`num_decoding_orders`, `seed`), útil para filtrar diseños generados por otros métodos o para detectar regiones problemáticas de un modelo estructural.
- Diseño con restricciones de sitio activo: fijando posiciones concretas y aplicando restricciones de aminoácidos por posición, se pueden preservar residuos catalíticos mientras se diversifica el resto de la secuencia.
- Humanización o estabilización de proteínas: partiendo de un esqueleto experimental, se generan variantes de secuencia que mantienen la geometría, evaluando después su NLL para priorizar candidatos.
- Diseño y empaquetado combinados: usando `ProteinMpnnDesignAndPackPipeline` junto con el MPNN Packer se obtienen secuencias y coordenadas de cadenas laterales en un solo flujo, listo para análisis o simulación posterior.
- Generación de bibliotecas de variantes para cribado: el muestreo de órdenes de decodificación permite producir múltiples secuencias por esqueleto, lo que facilita construir librerías diversas para experimentos de laboratorio.
- Integración en pipelines de diseño computacional de proteínas: al ser un modelo de ~1,67 M de parámetros y pesos safetensors, se puede ejecutar en CPU o en GPU modesta dentro de flujos automatizados de diseño y filtrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1,67 M de parámetros los pesos ocupan del orden de unos pocos MB en precisión completa, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; no se requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja son suficientes.
- Cabe en GPU consumer: sí, en cualquier modelo con suficiente memoria para el grafo y los tensores de la estructura de entrada.
- Opciones de despliegue: la vía documentada es la librería `ofoldx` (`pip install ofoldx`) con sus pipelines `design` y `score`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Esqueleto | Ruido de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/proteinmpnn-noise020 | 1,67 M | N, CA, C, O | 0,20 Å | AGPL-3.0 | Hugging Face (oteam) |
| oteam/proteinmpnn | 1,67 M | N, CA, C, O | Sin ruido documentado | AGPL-3.0 | Hugging Face (oteam) |
| oteam/proteinmpnn-noise010 | 1,67 M | N, CA, C, O | 0,10 Å | AGPL-3.0 | Hugging Face (oteam) |
| oteam/proteinmpnn-ca-only | 1,64 M | Solo CA | 0,20 Å | AGPL-3.0 | Hugging Face (oteam) |
| ProteinMPNN oficial (dauparas) | No disponible en la informacion | N, CA, C, O | No disponible | No disponible en la informacion | GitHub (dauparas/ProteinMPNN) |

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo original de ProteinMPNN no escribió esta ficha ni necesariamente respalda esta reimplementación; conviene validar los resultados frente al repositorio oficial.
- Dependencia de la librería `ofoldx`: los pesos requieren esta librería para cargarse y ejecutarse, lo que limita la portabilidad frente a implementaciones estándar.
- El ruido de 0,20 Å es el más alto de la familia de esqueleto completo; puede ser beneficioso con estructuras imprecisas, pero no se documenta su efecto comparativo en benchmarks.
- No hay datos publicados de benchmarks en la información disponible, por lo que no se puede evaluar su rendimiento frente a otras variantes con cifras.
- Modelo específico de dominio biológico: no sirve para tareas de lenguaje, agentes ni tool calling.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y su uso en servicios en red; conviene revisar las implicaciones antes de un uso comercial o en producción.
- Riesgo de sobreajuste a la distribución de esqueletos de entrenamiento: no se documenta la composición del dataset, por lo que se desconoce su cobertura estructural.
- No se documentan sesgos ni evaluaciones de robustez más allá del ruido de coordenadas.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/proteinmpnn-noise020
- Variante sin ruido: https://huggingface.co/oteam/proteinmpnn
- Variante con ruido 0,02 Å: https://huggingface.co/oteam/proteinmpnn-noise002
- Variante con ruido 0,10 Å: https://huggingface.co/oteam/proteinmpnn-noise010
- Variante con ruido 0,30 Å: https://huggingface.co/oteam/proteinmpnn-noise030
- Variante soluble: https://huggingface.co/oteam/solublempnn
- Variante solo CA: https://huggingface.co/oteam/proteinmpnn-ca-only
- Checkpoint del ejemplo oficial de entrenamiento: https://huggingface.co/oteam/proteinmpnn-training-example
- Código del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Documentación de OFoldX: https://ofoldx.valtech.ai/
- MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
- Paper: https://doi.org/10.1126/science.add2187
- Repositorio oficial de ProteinMPNN: https://github.com/dauparas/ProteinMPNN
