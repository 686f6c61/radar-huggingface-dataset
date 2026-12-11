# Ruslan-Akhmerov/DP-AuNPs

## Resumen

DP-AuNPs es un potencial interatómico de aprendizaje automático (machine-learning potential, MLP) específico para oro, desarrollado por Ruslan Akhmerov, Oleg Nedopekin e Irina I. Piyanzina. Se basa en el marco Deep Potential Smooth Edition (DeepPot-SE) y en el ecosistema DeePMD-kit, y está entrenado para reproducir energías y fuerzas DFT-PBE del oro en fases volumétricas, celdas deformadas, superficies con defectos, oro líquido y nanopartículas de oro.

No es un modelo de lenguaje: es un potencial interatómico pensado para simulaciones de dinámica molecular atomística con LAMMPS y DeePMD-kit. Su relevancia radica en que permite sustituir cálculos DFT de referencia por un potencial entrenado que reproduce esas energías y fuerzas con un coste computacional mucho menor, cubriendo un dominio amplio (bulk FCC, superficies, líquido y nanopartículas) dentro de un único modelo.

El repositorio contiene únicamente los pesos finales del modelo entrenado; los checkpoints intermedios no se conservaron. El código de entrenamiento y la construcción del conjunto de datos están en el repositorio de GitHub asociado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deep Potential Smooth Edition (DeepPot-SE), tipo `se_e2_a`, DeePMD-kit |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (potencial interatómico, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (inglés en documentación; el modelo opera sobre estructuras atómicas) |
| Licencia | apache-2.0 (la model card menciona "other / see the GitHub repository and paper") |
| Formato de pesos | pesos DeePMD-kit (repo de 0.4 GB); no disponible el detalle exacto de ficheros |
| Elemento soportado | Au únicamente (`type_map = ["Au"]`) |
| Librería | deepmd-kit |
| Tamaño del repositorio | 0.4 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura DeepPot-SE (`se_e2_a`) de DeePMD-kit, un esquema de potencial interatómico basado en descriptores locales del entorno atómico que se combinan mediante redes neuronales para predecir la energía total y las fuerzas. Está especializado en un único elemento, el oro (`type_map = ["Au"]`), lo que concentra toda la capacidad del modelo en la física del Au.

El entrenamiento se realizó sobre datos de referencia DFT-PBE que cubren fases volumétricas (FCC y celdas deformadas/tensionadas), superficies y defectos superficiales, oro líquido y nanopartículas de oro, según la model card. No se especifican en la información disponible el número de configuraciones, el número de tokens equivalente ni detalles sobre el esquema de muestreo del dataset. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal, que no aplican a este tipo de modelo.

## Capacidades

- Predicción de energías y fuerzas para configuraciones atómicas de oro dentro del dominio de entrenamiento.
- Simulación de oro volumétrico FCC y de celdas sometidas a tensión o deformación.
- Modelado de superficies de oro y defectos superficiales.
- Simulación de oro líquido.
- Estudio de nanopartículas de oro: morfología y estabilidad.
- Simulación de formación de vacantes, fusión y expansión térmica dentro del dominio de entrenamiento.
- Integración con LAMMPS mediante DeePMD-kit para dinámica molecular.
- No soporta tool calling, agentes ni razonamiento multi-step: no es un modelo generativo.
- No cubre propiedades electrónicas, ópticas, plasmónicas ni de estados excitados.

## Casos de uso

- Simulación de dinámica molecular de oro volumétrico: se usaría el potencial en LAMMPS con DeePMD-kit para reproducir energías y fuerzas DFT-PBE en celdas FCC y deformadas, sustituyendo cálculos DFT costosos en simulaciones de mayor escala.
- Estudio de superficies y defectos: permite simular superficies de Au con defectos para analizar su estabilidad y comportamiento estructural, un escenario para el que el modelo fue entrenado explícitamente.
- Simulación de fusión y expansión térmica: el potencial cubre oro líquido y procesos de fusión, por lo que puede emplearse en estudios de transiciones de fase y propiedades térmicas dentro del dominio.
- Cálculo de energía de formación de vacantes: adecuado para estimar la energetica de defectos puntuales en Au mediante relajaciones y dinámica molecular.
- Estudio de morfología y estabilidad de nanopartículas de oro: el modelo fue entrenado con nanopartículas, lo que permite explorar su estabilidad estructural en simulaciones atomísticas.
- Cribado de configuraciones estructurales: al ser mucho más rápido que DFT, puede usarse para generar y relajar grandes conjuntos de estructuras de Au antes de una validación DFT selectiva.
- Simulaciones a gran escala de sistemas de Au: integrado en LAMMPS, permite escalar a tamaños de sistema y tiempos de simulación inabarcables con DFT, siempre dentro del dominio de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un potencial interatómico de DeePMD-kit, el coste depende del tamaño del sistema y del número de átomos, no de una ventana de contexto.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; DeePMD-kit puede ejecutarse en CPU y GPU, pero no se documentan requisitos concretos.
- Opciones de despliegue: LAMMPS con DeePMD-kit (según la model card); otras opciones no documentadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros potenciales interatómicos de Au con los que comparar parámetros, dominio de entrenamiento o rendimiento.

## Limitaciones y advertencias

- El potencial es específico de Au: no debe usarse en sistemas que contengan otros elementos.
- No reproduce propiedades electrónicas, ópticas, plasmónicas ni de estados excitados.
- No está pensado para entornos de transferencia de carga o electroquímicos.
- Fuera de rango en presiones o temperaturas muy alejadas de los datos de entrenamiento.
- Las predicciones cuantitativas de virial o tensión requieren validación adicional.
- No debe usarse cuando se requiera precisión experimental sin un benchmark previo.
- La model card indica licencia "other / see the GitHub repository and paper", mientras que la ficha de Hugging Face figura como apache-2.0; conviene verificar la licencia efectiva antes de un uso comercial.
- Solo se conservan los pesos finales; no hay checkpoints intermedios para reproducir el entrenamiento desde el repositorio.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje; el riesgo equivalente es la extrapolación fuera del dominio de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Ruslan-Akhmerov/DP-AuNPs
- Repositorio de código y dataset: https://github.com/Ruslan-Akhmerov/DP-AuNPs-MLP-potential
- Paper: "DP-AuNPs: A Machine-Learning Potential for Gold Nanoparticles Across Bulk, Surface and Liquid Phases" (no se proporciona URL directa en la información disponible)
