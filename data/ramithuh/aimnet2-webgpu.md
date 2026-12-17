# ramithuh/aimnet2-webgpu

## Resumen

AIMNet2 (`wB97M-D3`) WebGPU Shards es una exportación de los pesos del potencial de red neuronal interatómico AIMNet2, originalmente desarrollado por el grupo de Olexandr Isayev (isayevlab) y publicado en Chemical Science en 2025. El paquete, mantenido por el usuario `ramithuh`, redistribuye los pesos en formato fragmentado (shards) en FP32 para su ejecución en navegador mediante WebGPU, dentro del ecosistema `denovo-webgpu-models` y la plataforma `denovo.run`.

No se trata de un modelo de lenguaje, sino de un potencial de mecánica molecular (MLIP, machine learning interatomic potential) entrenado para predecir energías, fuerzas y cargas atómicas de sistemas moleculares que contienen H, B, C, N, O, F, Si, P, S, Cl, As, Se, Br e I, tanto en estado neutro como cargado. El paquete incluye un ensamblado de 4 miembros, una tabla de parámetros DFT-D3BJ para corrección de dispersión y un manifiesto con verificación SHA-256.

Su relevancia radica en que permite ejecutar cálculos de química cuántica aproximada directamente en el navegador sin infraestructura de servidor, con una paridad numérica frente a la implementación PyTorch original del orden de 10^-6 eV en energía y fuerzas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de potencial interatómico AIMNet2 (MLIP), ensamblado de 4 miembros |
| Parametros totales | No disponible (pesos: 4 x 8,82 MB en FP32 + tabla D3 de 117,8 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo no textual) |
| Tipos de cuantizacion | FP32 (sin cuantizacion) |
| Idiomas soportados | No aplica (modelo de química computacional) |
| Licencia | MIT |
| Formato de pesos | Binarios propios: `member_{0..3}.bin`, `d3_table.bin`, `manifest.json` (SHA-256) |

## Arquitectura y entrenamiento

AIMNet2 es un potencial de red neuronal interatómico diseñado para cubrir moléculas neutras, iones, compuestos orgánicos y sistemas organometálicos/elementales. La arquitectura base es una red neuronal de mensajes (message passing) sobre grafos atómicos, con representaciones invariantes a rotaciones y traslaciones, que predice energía total, fuerzas atómicas (como gradiente de la energía) y cargas parciales. El ensamblado de 4 miembros reduce la varianza de las predicciones y permite estimar incertidumbre.

El entrenamiento original (Anstine, Zubatyuk e Isayev, Chemical Science 2025) se realizó sobre datos de referencia de química cuántica a nivel DFT (funcional wB97M con corrección de dispersión D3BJ, de ahí el sufijo `wB97M-D3`). El paquete distribuido aquí no contiene información sobre el número de tokens, la composición exacta del dataset ni detalles de fases de ajuste fino, por lo que esos datos se consideran no disponibles en esta ficha.

La innovación de esta exportación concreta es la fragmentación de los pesos en shards binarios con manifiesto SHA-256 y una tabla D3BJ separada, pensada para carga incremental y ejecución en WebGPU desde navegador (pure-ESM). Se reporta paridad frente a PyTorch FP32 en hardware GB10 con WebGPU sobre 10 moléculas: error máximo de energía 5,51e-6 eV, de fuerzas 6,92e-6 eV/Å, de cargas 3,09e-7 e y de incertidumbre energética 3,07e-6 eV.

## Capacidades

- Predicción de energía potencial de sistemas moleculares con elementos H, B, C, N, O, F, Si, P, S, Cl, As, Se, Br e I.
- Predicción de fuerzas atómicas (gradientes de energía) para dinámica molecular y optimización de geometrías.
- Predicción de cargas parciales atómicas.
- Soporte de especies neutras y cargadas.
- Estimación de incertidumbre mediante ensamblado de 4 miembros.
- Corrección de dispersión mediante tabla DFT-D3BJ integrada.
- Ejecución en navegador vía WebGPU (pure-ESM), sin backend de servidor.
- No soporta generación de texto, tool calling, agentes, visión ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Cribado conformacional en navegador: evaluar energías relativas de conformeros de moléculas orgánicas pequeñas directamente en el cliente, usando el ensamblado de 4 miembros para descartar predicciones con alta incertidumbre.
- Optimización de geometrías interactiva: integrar el modelo en una interfaz web que calcule fuerzas y permita relajar estructuras introducidas por el usuario, aprovechando la paridad de ~1e-6 eV/Å con PyTorch.
- Simulación de dinámica molecular de corta duración: usar las fuerzas predichas para pasos de integración en sistemas de decenas a cientos de átomos, con la corrección D3BJ para interacciones no enlazantes.
- Estimación de cargas parciales para análisis de reactividad: obtener cargas atómicas como aproximación a descriptores electrostáticos en pipelines de química computacional educativa o de prototipado.
- Validación de pipelines de química en el navegador: emplear el manifiesto SHA-256 y los shards para verificar integridad y reproducibilidad de resultados en entornos sin GPU dedicada.
- Docencia y demostraciones: ejecutar cálculos de energía y fuerzas en demos web (denovo.run) sin instalación local, para ilustrar conceptos de potenciales interatómicos y DFT.
- Detección de dominios fuera de distribución: usar la dispersión entre los 4 miembros del ensamblado como señal de alerta cuando el sistema evaluado se aleja de la química cubierta (elementos fuera de la lista o entornos inusuales).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de paridad numérica frente a la implementación PyTorch FP32 original en hardware GB10 con WebGPU sobre 10 moléculas:

| Metrica (paridad vs. PyTorch FP32) | Valor maximo |
|---|---|
| Error absoluto de energia (ΔE) | 5,51e-6 eV |
| Error absoluto de fuerzas (ΔF) | 6,92e-6 eV/Å |
| Error absoluto de cargas (Δq) | 3,09e-7 e |
| Error absoluto de incertidumbre energetica (Δσ_E) | 3,07e-6 eV |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos suman aproximadamente 35,3 MB en FP32 (4 x 8,82 MB) más 117,8 KB de tabla D3, por lo que el modelo cabe holgadamente en cualquier GPU con WebGPU disponible, incluidos iGPU y GPUs integradas.
- GPU recomendadas: cualquier GPU con soporte WebGPU (navegadores basados en Chromium); la model card cita hardware GB10 como referencia de validación.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer con WebGPU, y también en GPUs integradas modernas.
- Opciones de despliegue: ejecución en navegador vía WebGPU a través de `denovo-webgpu-models` y `denovo.run`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIMNet2 wB97M-D3 WebGPU Shards (este) | MLIP / potencial neuronal | No disponible (pesos ~35 MB FP32) | No aplica | MIT | Hugging Face (ramithuh/aimnet2-webgpu) |
| AIMNet2 wB97M-D3 (isayevlab) | MLIP / potencial neuronal | No disponible | No aplica | MIT | Hugging Face (isayevlab/aimnet2-wb97m-d3) |
| Otros MLIP (p. ej. MACE, NequIP) | Potenciales neuronales | No disponible en esta busqueda | No aplica | Variable | Repositorios publicos |

La comparativa se limita al modelo upstream y a la categoría general de potenciales neuronales; no se dispone de datos suficientes en la información proporcionada para una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Cobertura química restringida a los elementos H, B, C, N, O, F, Si, P, S, Cl, As, Se, Br e I; sistemas con otros elementos quedan fuera del dominio de entrenamiento.
- Es un potencial aproximado a nivel DFT (wB97M-D3BJ), no un método de química cuántica exacta; los errores frente a referencia experimental o CCSD(T) no se documentan en esta ficha.
- La paridad reportada (~1e-6 eV) es frente a la implementación PyTorch del propio modelo, no frente a datos experimentales.
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre un dataset de química computacional, puede degradarse en entornos de alta presión, especies radicalarias inusuales o clusters cargados alejados de la distribución de entrenamiento.
- El ensamblado de 4 miembros permite estimar incertidumbre, pero no se especifican umbrales calibrados para descartar predicciones.
- Licencia MIT: permite uso comercial con atribución, pero conviene revisar las condiciones de la licencia del modelo upstream (también MIT según la model card).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es 0,0 GB, lo que sugiere que la publicación es muy reciente o que los artefactos no están completamente indexados; conviene verificar la integridad de los shards con el manifiesto SHA-256 antes de usarlos en producción.
- No se documentan requisitos de versión de navegador ni de drivers WebGPU; la ejecución depende del soporte WebGPU del cliente.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/ramithuh/aimnet2-webgpu
- Modelo upstream: https://huggingface.co/isayevlab/aimnet2-wb97m-d3
- Repositorio WebGPU: https://github.com/ramithuh/denovo-webgpu-models/tree/main/models/aimnet2
- Plataforma: https://denovo.run
- Paper: Anstine, D. M., Zubatyuk, R., & Isayev, O. (2025). AIMNet2: a neural network potential to meet your neutral, charged, organic, and elemental-organic needs. Chemical Science, 16, 10228–10244. https://doi.org/10.1039/D4SC08572H
