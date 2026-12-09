# nidl-neurospin/neuro-jepa-vit-b

## Resumen

Neuro-JEPA ViT-B es un modelo fundacional de representacion para resonancia magnetica cerebral 3D, desarrollado por el grupo NYUMedML (NYU Langone Health) y empaquetado para la libreria nidl por el equipo de NeuroSpin (nidl-neurospin). Extiende el marco V-JEPA 2 al dominio volumetrico: en lugar de predecir pixeles, el modelo aprende a predecir representaciones latentes enmascaradas, lo que lo hace especialmente adecuado para extraccion de caracteristicas sin etiquetas en imagenes medicas.

La arquitectura es un Vision Transformer 3D (ViT-B, 12 capas) con mezcla de expertos dispersa (MoE) en el backbone, con 122 millones de parametros en el encoder y caracteristicas de 768 dimensiones. Se preentreno de forma auto-supervisada sobre aproximadamente 1,55 millones de exploraciones de resonancia magnetica cerebral (T1, T2 y FLAIR) procedentes de NYU Langone Health, lo que le confiere una cobertura modal y poblacional amplia.

Es relevante porque ofrece una alternativa de codificador congelado para tareas de neuroimagen (prediccion de edad, fenotipado, clasificacion diagnostica) sin necesidad de reentrenar desde cero, y porque el paquete nidl garantiza fidelidad bit a bit con el codigo oficial. El repositorio de nidl no contiene pesos: solo una configuracion que descarga los pesos originales (gated) desde NYUMedML/Neuro-JEPA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer 3D (ViT-B, 12 capas) con mezcla de expertos dispersa; backbone `VisionTransformer3DMoE`; preentrenamiento tipo JEPA (prediccion latente enmascarada) |
| Parametros totales | 122 M (encoder) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision 3D; entrada volumetrica fija 1 x 96 x 108 x 96) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen medica; sin capacidades linguisticas) |
| Licencia | Pesos: CC-BY-NC-ND 4.0 (no comercial, no clinico, sin derivados). Configuracion nidl: CeCILL-B |
| Formato de pesos | Pesos originales publicados por NYUMedML (gated); cargados via `nidl.estimators.external.NeuroJEPAWeights`; no disponible el formato exacto en la informacion proporcionada |

## Arquitectura y entrenamiento

El modelo sigue el paradigma JEPA (Joint Embedding Predictive Architecture) adaptado a volumenes 3D: el encoder procesa parches volumetricos y el objetivo de preentrenamiento consiste en predecir representaciones latentes de regiones enmascaradas a partir del contexto visible, en lugar de reconstruir intensidades. El backbone es un ViT-B de 12 capas con capas de mezcla de expertos dispersa, lo que incrementa la capacidad efectiva manteniendo 122 M de parametros en el encoder. La salida es un vector de 768 dimensiones por volumen.

El preentrenamiento se realizo de forma auto-supervisada sobre aproximadamente 1,55 millones de exploraciones de resonancia magnetica cerebral (T1w, T2w y FLAIR) de NYU Langone Health. La informacion disponible no detalla el numero exacto de tokens de entrenamiento, la composicion fina del dataset ni si se aplicaron etapas de RLHF/DPO (no aplicables en un modelo de representacion). Solo se publica el encoder: el predictor del marco JEPA permanece aleatorio en la configuracion de nidl, de modo que el uso previsto es la extraccion de caracteristicas con el encoder congelado o su ajuste fino supervisado.

## Capacidades

- Extraccion de caracteristicas de resonancia magnetica cerebral 3D (T1w, T2w, FLAIR) en un vector de 768 dimensiones por volumen.
- Aprendizaje auto-supervisado: no requiere etiquetas para producir representaciones utiles.
- Ajuste fino supervisado mediante el metodo `fit` del estimador nidl para tareas downstream (regresion, clasificacion).
- Preprocesamiento integrado (`NeuroJEPAPreprocessing`): reorientacion a RAS, reescalado de intensidades a [0, 1], recorte alrededor del cerebro y redimensionado a 96 x 108 x 96.
- Compatible con el ecosistema nidl y con DataLoader de PyTorch.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual y de representacion.

## Casos de uso

- Prediccion de edad cerebral: regresion ridge sobre caracteristicas congeladas; en el conjunto de test de OpenBHB (757 participantes) se reporta un MAE de 3,17 anos y R² de 0,88, lo que lo hace util como linea base en estudios de envejecimiento.
- Fenotipado y biobancos: extraccion de embeddings de grandes cohortes de resonancia magnetica para asociar variables clinicas o geneticas sin reentrenar el encoder.
- Clasificacion diagnostica: ajuste fino del encoder para tareas como deteccion de patologia o subtipos neurologicos a partir de T1/T2/FLAIR.
- Recuperacion y busqueda de imagenes: uso de los vectores de 768 dimensiones para indexar volumenes y buscar casos similares en bases de datos clinicas.
- Control de calidad y armonizacion: comparacion de embeddings entre centros o protocolos para detectar desviaciones de dominio.
- Investigacion traslacional: evaluacion de biomarcadores de imagen mediante representaciones preentrenadas en 1,55 millones de estudios, reduciendo la necesidad de anotaciones.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado |
|---|---|---|
| Prediccion de edad en OpenBHB (test, 757 participantes) | MAE | 3,17 anos |
| Prediccion de edad en OpenBHB (test, 757 participantes) | R² | 0,88 |
| Fidelidad frente al codigo oficial (OpenBHB, 3.984 imagenes) | Caracteristicas | Bit-identicas, preprocesamiento incluido |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a un modelo de imagen medica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 122 M de parametros en el encoder, la inferencia en precision completa requiere del orden de 0,5 GB para pesos, mas memoria para activaciones de volumen 3D (1 x 96 x 108 x 96).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en GPUs de consumo como RTX 3060/4060 en adelante, aunque el procesamiento volumetrico 3D puede beneficiarse de mayor memoria.
- Cabe en GPU de consumo: si, por el reducido numero de parametros del encoder.
- Opciones de despliegue: libreria nidl (`pip install nidl[hub]`), con `NeuroJEPA.from_pretrained` y `model.transform(loader)`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos fundacionales de neuroimagen (por ejemplo, otros codificadores auto-supervisados de resonancia magnetica), ni datos de parametros, contexto o licencia de alternativas.

## Limitaciones y advertencias

- Licencia de pesos CC-BY-NC-ND 4.0: prohibido el uso comercial, el uso clinico y la creacion de derivados. La configuracion nidl esta bajo CeCILL-B, pero los pesos mantienen su licencia original.
- Acceso restringido: los pesos estan en un repositorio gated (NYUMedML/Neuro-JEPA); es necesario solicitar acceso y autenticarse con `huggingface-cli login`.
- Solo se publica el encoder; el predictor JEPA permanece aleatorio, por lo que no debe usarse para tareas de prediccion latente completas sin ajuste.
- Entrada muy restringida: requiere resonancia magnetica craneal con skull-stripping, correccion de sesgo, registro afin a MNI152 a 1 mm y redimensionado a 96 x 108 x 96; volumenes fuera de este preprocesamiento pueden degradar las caracteristicas.
- Dominio limitado a tres modalidades (T1w, T2w, FLAIR) y a la poblacion de NYU Langone Health; posible sesgo demografico y de protocolo.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero las representaciones pueden no generalizar a patologias o poblaciones infrarrepresentadas.
- No debe usarse como dispositivo medico ni para decision clinica directa.
- El repositorio de nidl no contiene pesos: depende de la disponibilidad y del acceso al repositorio original de NYUMedML.

## Enlaces

- Hugging Face (configuracion nidl): https://huggingface.co/nidl-neurospin/neuro-jepa-vit-b
- Pesos originales (gated): https://huggingface.co/NYUMedML/Neuro-JEPA
- Paper: https://arxiv.org/abs/2606.14957
- Codigo original: https://github.com/NYUMedML/Neuro-JEPA
- Documentacion de nidl: https://neurospin-deepinsight.github.io/nidl
- Ejemplo en OpenBHB: https://neurospin-deepinsight.github.io/nidl/auto_examples/plot_pretrained_openbhb.html
- Repositorio nidl en GitHub: https://github.com/neurospin-deepinsight/nidl
